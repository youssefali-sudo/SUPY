# SUPY Open Decisions Register

This file tracks decisions that must be resolved before the relevant implementation begins.

| ID | Decision required | Why it matters | Required evidence | Status |
|---|---|---|---|---|
| ODR-001 | Final development reference device(s) | Determines BSP, drivers, resource budgets, and test plan | Exact model/revision, binaries, restoration path, local availability and cost | Open — Pixel 8a and Pixel Tablet are provisional candidates |
| ODR-002 | AOSP baseline | Determines API level, security support, compatibility, and build requirements | Supported release status, device vendor support, build feasibility | Blocked by ODR-001; Android 17/latest-release documented as evaluation candidate only |
| ODR-003 | Google Mobile Services strategy | Affects customer requirements, licensing, certification, and compatibility | OEM target-market needs and current program requirements | Open |
| ODR-004 | SUPY CLOUD hosting and data residency | Affects privacy, operating cost, reliability, and customer contracts | Data classification, target regions, budget, service-level goals | Open |
| ODR-005 | Identity and encryption-key architecture | Affects account recovery, E2EE feasibility, and key lifecycle design | Threat model, recovery requirements, key lifecycle design | Open |
| ODR-006 | Update signing and release ownership | Critical for device integrity and OEM operations | Boot-chain capabilities, key custody model, rollback/recovery support | Blocked by ODR-001 |
| ODR-007 | Local AI model and runtime | Depends on device RAM, storage, NPU/GPU/CPU, and latency budget | Benchmark on reference hardware and model license review | Blocked by ODR-001 |
| ODR-008 | White Label customization limits | Prevents partner branding from weakening platform guarantees | Configuration schema, mandatory notices, security invariants | Open — baseline defined in OEM platform specification |
| ODR-009 | Commercial OEM chipset/BSP family | Determines scalable phone/tablet hardware coverage and long-term maintenance | OEM/ODM documentation, source access, firmware rights, support lifecycle | Open — separate from Pixel research devices |
| ODR-010 | AOSP build-host strategy | Full source builds require substantial Linux host resources and may incur cloud costs | Host specification, storage, RAM, build-time and cost estimate | Requirements documented; actual host and budget remain open |
| ODR-011 | OEM configuration schema and approval workflow | Controls safe, repeatable White Label customization | Versioned schema, validation rules, signing and review authority | Open |
| ODR-012 | Production OTA service ownership and SLA | Defines update reliability, operations cost, and partner obligations | Hosting model, rollout design, incident response, service targets | Open |
| ODR-013 | GMS requirement by target market | Determines licensing and compatibility workstreams | Written customer/market requirements and applicable program criteria | Open |
| ODR-014 | SUPY/OEM signing-key custody | Protects device integrity and defines manufacturing handoff | Threat model, custody agreement, HSM/key process, recovery plan | Open |
| ODR-015 | Minimum support lifecycle | Sets realistic security maintenance and end-of-life commitments | Vendor support commitments, staffing and cost model, contract terms | Open |

## Decision rules

- Do not guess hardware capabilities from a product family name.
- Do not select a chipset or AOSP version solely because it is popular.
- Do not promise Google services, update support, or security properties before requirements are verified.
- Resolve each decision through an ADR or a linked specification.
- Record assumptions separately from confirmed facts.
- Do not purchase or flash a reference device until its exact hardware revision, binary availability, restoration route, and cost have been checked.
