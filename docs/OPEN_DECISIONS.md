# SUPY Open Decisions Register

This file tracks decisions that must be resolved before the relevant implementation begins.

| ID | Decision required | Why it matters | Required evidence | Status |
|---|---|---|---|---|
| ODR-001 | First target device category and reference device | Determines BSP, drivers, resource budgets, and test plan | Exact model/revision, chipset, vendor documentation, device access | Open |
| ODR-002 | AOSP baseline | Determines API level, security support, compatibility, and build requirements | Supported release status, device vendor support, build feasibility | Blocked by ODR-001 |
| ODR-003 | Google Mobile Services strategy | Affects customer requirements, licensing, certification, and compatibility | OEM target-market needs and current program requirements | Open |
| ODR-004 | SUPY CLOUD hosting and data residency | Affects privacy, operating cost, reliability, and customer contracts | Data classification, target regions, budget, service-level goals | Open |
| ODR-005 | Identity and encryption-key architecture | Affects account recovery, E2EE feasibility, device enrollment, and support | Threat model, recovery requirements, key lifecycle design | Open |
| ODR-006 | Update signing and release ownership | Critical for device integrity and OEM operations | Boot-chain capabilities, key custody model, rollback/recovery support | Blocked by ODR-001 |
| ODR-007 | Local AI model and runtime | Depends on device RAM, storage, NPU/GPU/CPU, and latency budget | Benchmark on reference hardware and model license review | Blocked by ODR-001 |
| ODR-008 | White Label customization limits | Prevents partner branding from weakening platform guarantees | Configuration schema, mandatory notices, security invariants | Open |

## Decision rules

- Do not guess hardware capabilities from a product family name.
- Do not select a chipset or AOSP version solely because it is popular.
- Do not promise Google services, update support, or security properties before requirements are verified.
- Resolve each decision through an ADR or a linked specification.
- Record assumptions separately from confirmed facts.
