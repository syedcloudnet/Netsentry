"""Run the built-in NETSENTRY BGP demonstration."""

from .bgp import BgpRoute, select_best_path


def main() -> None:
    routes = [
        BgpRoute(prefix="203.0.113.0/24", next_hop="192.0.2.1", neighbor_ip="192.0.2.1",
                 neighbor_as=64512, weight=0, local_pref=200, as_path=(64512, 64496),
                 origin="igp", med=50, ebgp=True, igp_metric=10,
                 router_id="10.0.0.1", source="DX-PRIMARY"),
        BgpRoute(prefix="203.0.113.0/24", next_hop="192.0.2.5", neighbor_ip="192.0.2.5",
                 neighbor_as=64512, weight=0, local_pref=100, as_path=(64512, 64496),
                 origin="igp", med=100, ebgp=True, igp_metric=20,
                 router_id="10.0.0.2", source="DX-SECONDARY"),
        BgpRoute(prefix="203.0.113.0/24", next_hop="192.0.2.9", neighbor_ip="192.0.2.9",
                 neighbor_as=64512, weight=0, local_pref=80, as_path=(64512, 64496),
                 origin="igp", med=150, ebgp=True, igp_metric=30,
                 router_id="10.0.0.3", source="VPN-BACKUP"),
    ]
    result = select_best_path(routes)
    print(f"NETSENTRY BGP analysis — {result.prefix}")
    print(f"Best path: {result.best_path.source} via {result.best_path.next_hop}")
    print(f"Neighbor AS: {result.best_path.neighbor_as}; Local Preference: {result.best_path.local_pref}")
    print("\nDecision trace:")
    for index, step in enumerate(result.decision_trace, start=1):
        print(f"{index}. {step.attribute}: {step.explanation}")
    print(f"\nPaths considered: {result.considered_paths}; invalid paths rejected: {result.rejected_invalid_paths}")


if __name__ == "__main__":
    main()
