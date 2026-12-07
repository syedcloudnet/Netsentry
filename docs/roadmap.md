# NETSENTRY Roadmap

This roadmap describes intended work, not completed capabilities.

## Milestone 0 — Project foundation
- [x] Establish repository and project documentation
- [x] Define initial BGP route data model
- [x] Implement explainable best-path selection MVP
- [x] Add sample routes and automated tests
- [ ] Review model behavior against selected Cisco platform documentation

## Milestone 1 — BGP analysis
- [ ] Add JSON input/output schema and validation errors
- [ ] Add support for IPv6 prefixes
- [ ] Add configurable decision-policy profiles
- [ ] Expand tests for missing attributes and route eligibility
- [ ] Document differences between the educational model and vendor implementations

## Milestone 2 — Failure simulation
- [ ] Model BGP peers and session state
- [ ] Simulate neighbor failure and route withdrawal
- [ ] Recalculate best paths after events
- [ ] Show before/after route selection and decision traces
- [ ] Clearly distinguish simulated outcomes from observed network state

## Milestone 3 — Reproducible labs
- [ ] Add FRRouting lab examples
- [ ] Add Containerlab topology definitions
- [ ] Capture sample show-command outputs
- [ ] Compare engine results with actual lab behavior

## Milestone 4 — Configuration analysis
- [ ] Evaluate Batfish integration
- [ ] Parse sanitized configuration examples
- [ ] Add reachability and policy checks
- [ ] Generate machine-readable reports

## Milestone 5 — Hybrid cloud models
- [ ] Model Direct Connect and Site-to-Site VPN connectivity
- [ ] Represent Transit Gateway attachments and route tables
- [ ] Add read-only AWS inventory integration
- [ ] Document AWS-specific routing behavior and limitations

## Milestone 6 — User interface and diagnostics
- [ ] Define stable API contracts
- [ ] Build topology and route-analysis views
- [ ] Add event timelines and diagnostic reports
- [ ] Evaluate optional AI-assisted summaries with evidence-linked explanations

## Release discipline

A milestone is complete only when its behavior is documented, covered by tests and reproducible from the repository. Roadmap checkboxes should be updated only after the work is implemented and verified.
