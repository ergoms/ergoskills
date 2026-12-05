I recommend **one authoritative status record for each release**, with the existing local command showing a clearly labeled last-known status during outages. DEC-018 gives each checkout an independent `release-status.json`, so two workers can each read a successfully written file and see different results. Moving the source of truth outside the checkout requires project-owner approval. [project-context.md](<[local path]>)

| Worker placement | Recommended storage | Operational tradeoff |
|---|---|---|
| All production workers share one host | A host-local SQLite database outside the checkouts | Transactions serialize updates and reads work without network access. The host owner manages permissions, backups, and recovery. |
| Production workers span hosts | An existing durable store reachable by all workers, with consistent reads and conditional writes | The store owner manages availability and recovery. The local command can still show the last confirmed value during an outage, with its age visible. |

For either design, I’d have the release coordinator assign each attempt a monotonically increasing generation and authorize updates for that attempt. The store should reject writes from older attempts, and retrying an accepted update should leave the same result. During an outage, the command should show the cached generation and when it was last confirmed, or report that status is unavailable if no cached value exists.

**Implementation and runtime verification are blocked.** The workspace contains the design context but no release tooling to inspect or run. Before implementation, the owner needs to confirm worker placement, approve the new storage boundary and writer precedence, and decide how old a cached status may be for release decisions.

The acceptance checks are concrete. Two checkouts must read the same committed generation, an older attempt finishing late must leave the newer status intact, and an outage must produce either a visibly stale cached result or an unavailable result.
