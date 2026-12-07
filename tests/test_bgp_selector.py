import unittest

from netsentry.bgp import BgpRoute, select_best_path


def route(source: str, **overrides: object) -> BgpRoute:
    values: dict[str, object] = {
        "prefix": "203.0.113.0/24",
        "next_hop": "192.0.2.1",
        "neighbor_ip": "192.0.2.1",
        "neighbor_as": 64512,
        "source": source,
    }
    values.update(overrides)
    return BgpRoute(**values)  # type: ignore[arg-type]


class TestBgpBestPath(unittest.TestCase):
    def test_highest_weight_wins(self) -> None:
        result = select_best_path([route("A", weight=50), route("B", weight=100)])
        self.assertEqual(result.best_path.source, "B")

    def test_local_preference_wins_after_weight(self) -> None:
        result = select_best_path([route("A", local_pref=100), route("B", local_pref=250)])
        self.assertEqual(result.best_path.source, "B")

    def test_shorter_as_path_wins(self) -> None:
        result = select_best_path([
            route("A", as_path=(65010, 65020, 65030)),
            route("B", as_path=(65040,)),
        ])
        self.assertEqual(result.best_path.source, "B")

    def test_med_compared_for_same_neighbor_as(self) -> None:
        result = select_best_path([route("A", med=200), route("B", med=50)])
        self.assertEqual(result.best_path.source, "B")

    def test_med_skipped_across_different_neighbor_as(self) -> None:
        result = select_best_path([
            route("A", neighbor_as=64512, med=1, router_id="10.0.0.2"),
            route("B", neighbor_as=64513, med=500, router_id="10.0.0.1"),
        ])
        self.assertEqual(result.best_path.source, "B")
        self.assertTrue(any("skipped" in step.explanation for step in result.decision_trace))

    def test_ebgp_preferred_over_ibgp(self) -> None:
        result = select_best_path([route("iBGP", ebgp=False), route("eBGP", ebgp=True)])
        self.assertEqual(result.best_path.source, "eBGP")

    def test_invalid_paths_are_rejected(self) -> None:
        result = select_best_path([route("invalid", valid=False), route("valid")])
        self.assertEqual(result.best_path.source, "valid")
        self.assertEqual(result.rejected_invalid_paths, 1)

    def test_rejects_mixed_prefixes(self) -> None:
        with self.assertRaises(ValueError):
            select_best_path([route("A"), route("B", prefix="198.51.100.0/24")])

    def test_rejects_no_valid_paths(self) -> None:
        with self.assertRaises(ValueError):
            select_best_path([route("A", valid=False)])


if __name__ == "__main__":
    unittest.main()
