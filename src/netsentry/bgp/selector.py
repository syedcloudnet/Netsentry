"""Explainable, deliberately scoped BGP best-path selection model."""

from dataclasses import dataclass
from ipaddress import ip_address
from typing import Callable, Iterable

from .models import BgpRoute


@dataclass(frozen=True)
class DecisionStep:
    attribute: str
    explanation: str
    candidates_before: int
    candidates_after: int


@dataclass(frozen=True)
class SelectionResult:
    prefix: str
    best_path: BgpRoute
    decision_trace: tuple[DecisionStep, ...]
    considered_paths: int
    rejected_invalid_paths: int


def _retain_best(
    candidates: list[BgpRoute],
    key: Callable[[BgpRoute], object],
    *,
    highest: bool,
    attribute: str,
    explanation: str,
    trace: list[DecisionStep],
) -> list[BgpRoute]:
    if len(candidates) <= 1:
        return candidates
    best_value = (max if highest else min)(key(route) for route in candidates)
    retained = [route for route in candidates if key(route) == best_value]
    trace.append(DecisionStep(
        attribute=attribute,
        explanation=f"{explanation} Selected value: {best_value!r}.",
        candidates_before=len(candidates),
        candidates_after=len(retained),
    ))
    return retained


def select_best_path(routes: Iterable[BgpRoute]) -> SelectionResult:
    """Select one best path using NETSENTRY's documented educational policy.

    MED is compared only if all candidates still tied after Origin share the
    same neighboring AS. This conservative MVP rule avoids comparing MED
    values across different neighboring autonomous systems by default.
    """
    supplied = list(routes)
    if not supplied:
        raise ValueError("At least one BGP route is required")

    prefixes = {route.prefix for route in supplied}
    if len(prefixes) != 1:
        raise ValueError("All candidate routes must have the same destination prefix")

    valid = [route for route in supplied if route.valid]
    rejected = len(supplied) - len(valid)
    if not valid:
        raise ValueError("No valid BGP paths are available for this prefix")

    candidates = valid
    trace: list[DecisionStep] = []
    stages: tuple[tuple[str, Callable[[BgpRoute], object], bool, str], ...] = (
        ("weight", lambda r: r.weight, True, "Cisco Weight: highest value is preferred."),
        ("local_preference", lambda r: r.local_pref, True, "Local Preference: highest value is preferred."),
        ("locally_originated", lambda r: r.locally_originated, True, "A locally originated route is preferred."),
        ("as_path_length", lambda r: len(r.as_path), False, "Shortest AS_PATH is preferred."),
        ("origin", lambda r: {"igp": 0, "egp": 1, "incomplete": 2}[r.origin], False,
         "Origin preference is IGP, then EGP, then Incomplete."),
    )
    for attribute, key, highest, explanation in stages:
        candidates = _retain_best(candidates, key, highest=highest,
                                  attribute=attribute, explanation=explanation, trace=trace)

    if len(candidates) > 1 and len({route.neighbor_as for route in candidates}) == 1:
        candidates = _retain_best(
            candidates, lambda r: r.effective_med, highest=False,
            attribute="med", explanation="MED: lowest value is preferred among paths from the same neighboring AS.",
            trace=trace,
        )
    elif len(candidates) > 1:
        trace.append(DecisionStep(
            attribute="med",
            explanation="MED comparison skipped because tied paths were learned from different neighboring ASes.",
            candidates_before=len(candidates), candidates_after=len(candidates),
        ))

    remaining_stages: tuple[tuple[str, Callable[[BgpRoute], object], bool, str], ...] = (
        ("ebgp_over_ibgp", lambda r: r.ebgp, True, "An eBGP path is preferred over an iBGP path."),
        ("igp_metric", lambda r: r.igp_metric, False, "Lowest IGP metric to the BGP next hop is preferred."),
        ("router_id", lambda r: int(ip_address(r.router_id)), False, "Lowest BGP router ID is preferred in this MVP."),
        ("neighbor_ip", lambda r: int(ip_address(r.neighbor_ip)), False, "Lowest neighbor IP provides a deterministic final tie-break in this MVP."),
    )
    for attribute, key, highest, explanation in remaining_stages:
        candidates = _retain_best(candidates, key, highest=highest,
                                  attribute=attribute, explanation=explanation, trace=trace)

    # If every modeled attribute is identical, preserve input order explicitly.
    winner = candidates[0]
    return SelectionResult(
        prefix=winner.prefix,
        best_path=winner,
        decision_trace=tuple(trace),
        considered_paths=len(supplied),
        rejected_invalid_paths=rejected,
    )
