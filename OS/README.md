# SUPY OS

This directory is reserved for SUPY-owned operating-system integration, device configuration, system services, and AOSP-related manifests or patches.

Do not copy a complete AOSP source tree here by default. First select a baseline, confirm hardware/BSP availability, and define a license-aware manifest and patch workflow.

Implementation must document supported devices, build prerequisites, boot/update behavior, hardware test evidence, and known limitations.


## Current active platform direction

The active product direction is Ubuntu Touch + Lomiri. SUPY-owned board-independent interfaces live under core/, while board-specific support is kept separate and must be based on verified sources for an exact board. Existing AOSP material remains preserved as historical engineering work; it is not silently treated as Ubuntu Touch implementation.

See docs/UBUNTU_TOUCH/SUPY_CORE_ARCHITECTURE_V1.md and docs/DECISIONS/ADR-0007-board-independent-supy-core.md.
