# ADR-0001: Commercial Branding Model

- Status: Accepted
- Date: 2026-12-27
- Decision owner: Founder

## Context

SUPY is intended to serve device manufacturers while also building recognition for its own platform.

## Decision

SUPY will support both:
1. **SUPY Original:** the product is delivered under the SUPY identity.
2. **SUPY White Label:** an authorized OEM may customize approved product identity elements for its own device offering.

## Consequences

- Branding must be configuration-driven rather than maintained as unrelated forks.
- OEM-specific builds must remain traceable to a common source revision.
- Security notices, required open-source notices, update provenance, and legally required attributions cannot be removed through branding configuration.
- Customer-specific signing keys and credentials must be isolated from the shared source repository.
- Commercial rights, support scope, ownership, and permitted modifications require written agreements reviewed by qualified counsel.

## Revisit when

A target OEM requires a materially different licensing, support, or source-delivery model.
