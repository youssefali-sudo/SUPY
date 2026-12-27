# ADR-0003: Phone and Tablet as First SUPY OS Form Factors

- Status: Accepted for product scope; reference devices remain provisional
- Date: 2026-12-27
- Decision owner: Founder

## Context

SUPY OS is intended to serve smartphone and tablet manufacturers. The product should not become two unrelated operating systems.

## Decision

1. SUPY OS will target smartphones and tablets from the beginning.
2. The platform will share core services, security policy, design foundations, and application contracts.
3. Form-factor-specific behavior will be implemented through adaptive UI and explicit device configurations.
4. Google Pixel 8a (`akita`) and Google Pixel Tablet (`tangorpro`) are provisional development research candidates because both appear in Google's published Pixel GKI kernel documentation.
5. These devices are not a common hardware platform: Pixel 8a uses Tensor G3 and Pixel Tablet uses Tensor G2.
6. Pixel candidates are not the final commercial OEM platform and must not be purchased or flashed until feasibility checks are complete.

## Consequences

- Maintain separate phone and tablet qualification matrices.
- Maintain device-specific kernel, vendor, firmware, HAL, and binary requirements.
- Do not assume hardware support transfers between devices.
- Build adaptive UI and shared platform abstractions before claiming cross-device support.
- Select the commercial SoC/BSP with an OEM partner based on source access, maintenance, licensing, certification, and lifecycle support.

## Revisit when

A target OEM supplies a supported BSP/device family or evidence shows that the proposed reference devices are unavailable, unsuitable, or not maintainable.
