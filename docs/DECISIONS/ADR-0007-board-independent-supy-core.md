# ADR-0007: Board-independent SUPY Core with replaceable board support

- Status: Accepted engineering direction
- Date: 2026-12-27
- Related: ADR-0006, docs/UBUNTU_TOUCH/SUPY_CORE_ARCHITECTURE_V1.md
- Supersedes: None

## Context

The project owner has no physical components or dedicated build workstation. SUPY must therefore make progress on the shared operating-system product layer without assuming access to one specific development board.

A completely universal boot image is not technically realistic. Boot firmware, kernel, device tree, hardware drivers, vendor firmware and hardware adaptation vary by board. UBports documentation confirms that Ubuntu Touch shares much of its root filesystem while device hardware integration differs; Android-origin devices may require device-specific Halium and vendor components.

## Decision

Build SUPY Core as a board-independent userland/product integration layer on the selected Ubuntu Touch + Lomiri foundation. Keep board-specific support in separate board profiles and board-support packages (BSPs), connected through a narrow versioned provider interface.

The common core owns:
- SUPY product identity and release metadata.
- Capability registry and status vocabulary.
- SUPY settings integration and adaptive Arabic/English experience.
- Integration with upstream security and update policy.
- Privacy-preserving diagnostics metadata.

The board-specific layer owns:
- Boot chain and firmware details.
- Kernel, device tree and hardware drivers.
- Halium or mainline hardware adaptation.
- Vendor components, where required and legally distributable.
- Board-specific capability evidence and recovery information.

## Security constraints

- The provider interface is read-only discovery in v1.
- It must not expose arbitrary shell execution, raw partition writes, bootloader modification or unrestricted privileged operations.
- Hardware actions remain delegated to trusted upstream services and permission controls.
- Unknown capability states must never be treated as available.
- A board is not qualified by metadata validation alone; reproducible build, boot, hardware, recovery and security evidence are mandatory.

## Consequences

- SUPY Core can be developed and reviewed without owning a physical board.
- A partner can later contribute a board-specific BSP without forking the shared core.
- A single universal image is not promised; each supported board requires its own integration and qualification.
- Current work is contracts, interfaces and validation scaffolding. It is not yet a compiled runtime service or bootable system image.

## References

- UBports porting introduction: https://docs.ubports.com/en/latest/porting/introduction/Intro.html
- UBports kernel and hardware abstraction: https://docs.ubports.com/en/latest/systemdev/kernel-hal.html
- UBports architecture: https://ubports.com/architecture
