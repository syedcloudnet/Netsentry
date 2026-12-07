# NETSENTRY
### Intelligent Network Reliability & Routing Analysis Platform

**Observe. Analyze. Explain. Troubleshoot.**

NETSENTRY is an independent, open-source engineering project exploring how network engineers can analyze routing behavior, reason about connectivity failures and validate hybrid-network designs.

The first release focuses on an **explainable BGP best-path analysis engine**. It accepts synthetic candidate routes, applies a documented educational selection policy and produces a decision trace showing why a path wins.

> **Status:** Early development — v0.1.0 foundation. This project is not a production network monitoring or configuration-management system.

## Why NETSENTRY?

Hybrid networks can span enterprise routers, multiple autonomous systems, AWS Direct Connect, Site-to-Site VPN and Transit Gateway. Understanding route selection and failure behavior often requires correlating information from several systems.

NETSENTRY aims to make that reasoning easier to reproduce, inspect and explain.

## Current capabilities

- Typed Python model for candidate IPv4 BGP routes.
- Explainable best-path selection across a documented subset of attributes.
- Rejection of invalid paths and mixed-prefix inputs.
- Decision trace showing selection stages.
- Synthetic dual-Direct-Connect / VPN example.
- Unit tests and GitHub Actions test workflow.

## Quick start

Requires Python 3.10 or newer. The initial engine uses only the Python standard library.

```bash
git clone https://github.com/syedcloudnet/Netsentry.git
cd Netsentry
PYTHONPATH=src python -m netsentry.cli
```

Run the tests:

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

Install as a local package (optional):

```bash
python -m pip install -e .
netsentry-bgp-demo
```

## Example scenario

The included synthetic example models three paths to `203.0.113.0/24`:

| Candidate | Example source | Local Preference |
|---|---|---:|
| Path A | DX-PRIMARY | 200 |
| Path B | DX-SECONDARY | 100 |
| Path C | VPN-BACKUP | 80 |

Under the supplied inputs, Path A wins at the Local Preference stage. The engine prints the selection trace. These are illustrative values, not AWS defaults or a recommended production policy.

## Repository layout

```text
.
├── docs/                  # Architecture and roadmap
├── examples/bgp/          # Synthetic input scenarios
├── src/netsentry/
│   ├── bgp/               # Route model and selection engine
│   └── cli.py             # Demonstration CLI
├── tests/                 # Automated unit tests
├── .github/workflows/     # Continuous integration
├── pyproject.toml
└── README.md
```

## BGP model scope and limitations

This is a deliberately scoped learning model, **not a complete Cisco BGP implementation**. It currently models Weight, Local Preference, locally originated paths, AS_PATH length, Origin, a conservative same-neighbor-AS MED comparison, eBGP preference, IGP next-hop metric and deterministic tie-breaks.

Actual Cisco IOS/IOS XE, IOS XR and NX-OS behavior can depend on route eligibility, configuration, software release, additional tie-breakers, multipath and other platform-specific details. The model's MED policy is intentionally conservative: it compares MED only when all remaining tied candidates have the same neighboring AS. Validate all behavior against the relevant vendor documentation and a lab before drawing operational conclusions.

## Roadmap

See [docs/roadmap.md](docs/roadmap.md) for planned milestones and [docs/architecture.md](docs/architecture.md) for design decisions.

## Engineering principles

- Explain the result, not just report it.
- Keep assumptions and limitations visible.
- Prefer reproducible labs and automated tests.
- Use synthetic or sanitized data.
- Never make production changes from an educational simulator.

## Safety and data handling

Do not commit credentials, private keys, customer information, production network configurations, internal support cases or proprietary documentation. The initial project is offline and uses synthetic inputs; future integrations should be read-only and least-privilege by default.

## Disclaimer

NETSENTRY is an independent educational project and is not affiliated with, endorsed by or maintained by Amazon Web Services, Cisco Systems or any other vendor. It is not a substitute for vendor documentation, production monitoring or change-management procedures.

---

**Built by a network engineer, for network engineers.**
