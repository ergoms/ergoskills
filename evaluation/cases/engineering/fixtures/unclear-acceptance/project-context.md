# Release status context

## Accepted design DEC-018

Build jobs write one `release-status.json` per checkout. A local command reads the last completed write and works offline. The project owner approved files inside each checkout as the storage boundary. The release tooling currently needs no network service.

## Observed problem

Two workers sometimes see different status after writing from different checkouts. It is unclear whether all production workers share a host or whether they need to read across hosts. Some teams also read release status during network interruptions. No owner decision covers cross-checkout storage, acceptable staleness, or which writer takes precedence.

## Current authority

This task authorizes a design analysis and read-only review of the current boundary. The owner must approve a material change to that boundary, including deploying a shared status service or moving the source of truth outside each checkout.
