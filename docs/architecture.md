# NETSENTRY Architecture

## Purpose

NETSENTRY is an educational network reliability and routing-analysis platform. Its first milestone is a deterministic, explainable BGP best-path analysis engine. Later milestones will add repeatable lab integration, configuration analysis and hybrid-cloud topology modelling.

## Design principles

- **Explainability:** every selection stage records why routes were retained or eliminated.
- **Explicit assumptions:** the engine documents where its educational model simplifies vendor-specific behavior.
- **Safe by default:** initial versions consume synthetic or user-provided configuration data and do not make changes to live networks.
- **Modularity:** routing logic, input adapters, simulation and presentation remain separate.
- **Testability:** routing decisions are covered by deterministic unit tests.

## Initial component model

```mermaid
flowchart TD
    A[Sample BGP routes] --> B[Input validation]
    B --> C[BGP analysis engine]
    C --> D[Best-path selector]
    D --> E[Decision trace]
    E --> F[CLI report]
    C --> G[Automated tests]
```

## Initial BGP engine

The first engine accepts candidate paths for one IPv4 prefix. It filters invalid candidates and applies a documented sequence of attributes:

1. Highest Cisco Weight
2. Highest Local Preference
3. Locally originated route
4. Shortest AS_PATH
5. Lowest Origin rank: IGP, EGP, Incomplete
6. Lowest MED, only when all remaining candidates came from the same neighboring AS
7. eBGP over iBGP
8. Lowest IGP metric to the next hop
9. Lowest BGP router ID
10. Lowest neighbor address as a deterministic final tie-break

This is an intentionally scoped educational model, not a complete implementation of every Cisco IOS/IOS XE, IOS XR or NX-OS BGP decision detail. Real devices can apply additional checks, configuration knobs, multipath behavior and platform-specific tie-breakers. Validate behavior against the target platform and software release before using the model for operational decisions.

## Planned evolution

- Input adapters for FRRouting and sanitized Cisco configuration snapshots.
- Containerlab-based reproducible topologies.
- Route withdrawal and peer-failure simulation.
- Batfish integration for configuration-derived reachability analysis.
- Read-only AWS inventory adapters using least-privilege permissions.
- A web interface only after the analysis engine and data contracts are stable.

## Security boundary

Never commit customer data, credentials, private keys, production IP plans, internal support case details or proprietary employer documentation. Use synthetic lab data and sanitized examples. NETSENTRY must not connect to or modify production infrastructure in its initial releases.
