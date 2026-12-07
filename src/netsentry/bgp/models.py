"""Typed data model for a candidate BGP path."""

from dataclasses import dataclass
from ipaddress import IPv4Address, IPv4Network, ip_address, ip_network


@dataclass(frozen=True)
class BgpRoute:
    """A simplified IPv4 BGP path used by the NETSENTRY educational engine.

    The model represents one candidate path to a prefix. It is not a complete
    representation of every attribute or path state maintained by a router.
    """

    prefix: str
    next_hop: str
    neighbor_ip: str
    neighbor_as: int
    weight: int = 0
    local_pref: int = 100
    locally_originated: bool = False
    as_path: tuple[int, ...] = ()
    origin: str = "igp"
    med: int | None = None
    ebgp: bool = True
    igp_metric: int = 0
    router_id: str = "0.0.0.0"
    valid: bool = True
    source: str = "unspecified"

    def __post_init__(self) -> None:
        network = ip_network(self.prefix, strict=False)
        if not isinstance(network, IPv4Network):
            raise ValueError("Only IPv4 prefixes are supported in NETSENTRY v0.1.0")
        object.__setattr__(self, "prefix", str(network))
        for field_name in ("next_hop", "neighbor_ip", "router_id"):
            address = ip_address(getattr(self, field_name))
            if not isinstance(address, IPv4Address):
                raise ValueError(f"{field_name} must be an IPv4 address")
            object.__setattr__(self, field_name, str(address))
        if self.neighbor_as < 0 or self.weight < 0 or self.local_pref < 0:
            raise ValueError("AS number, weight and local preference cannot be negative")
        if self.med is not None and self.med < 0:
            raise ValueError("MED cannot be negative")
        if self.igp_metric < 0:
            raise ValueError("IGP metric cannot be negative")
        if self.origin.lower() not in {"igp", "egp", "incomplete"}:
            raise ValueError("origin must be 'igp', 'egp' or 'incomplete'")
        object.__setattr__(self, "origin", self.origin.lower())
        object.__setattr__(self, "as_path", tuple(self.as_path))

    @property
    def effective_med(self) -> int:
        """Return the MVP's MED comparison value (missing MED is treated as 0)."""
        return 0 if self.med is None else self.med

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly representation of this route."""
        return {
            "prefix": self.prefix,
            "next_hop": self.next_hop,
            "neighbor_ip": self.neighbor_ip,
            "neighbor_as": self.neighbor_as,
            "weight": self.weight,
            "local_pref": self.local_pref,
            "locally_originated": self.locally_originated,
            "as_path": list(self.as_path),
            "origin": self.origin,
            "med": self.med,
            "ebgp": self.ebgp,
            "igp_metric": self.igp_metric,
            "router_id": self.router_id,
            "valid": self.valid,
            "source": self.source,
        }
