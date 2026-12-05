Use one authoritative release status record and keep `release-status.json` in each checkout as the last confirmed snapshot for offline reads. Under DEC-018, each checkout has its own source of truth, so workers can legitimately report different results. Atomic writes protect readers from partial files, but they cannot make separate files agree. Project constraints

| Worker placement | Recommended storage | Operational tradeoff |
|---|---|---|
| All workers share one host | A host-local SQLite database at a common path | Transactions serialize updates without a network dependency. The build host owner manages the database path, permissions, and recovery. |
| Workers span hosts | An existing shared store with strongly consistent reads and conditional writes, if available | Workers need connectivity for a current view. The store owner manages access and recovery. A dedicated service is a fallback if existing infrastructure cannot meet those requirements. |

For either backend, I’d propose that the newest eligible build for a release wins, using a generation assigned by the build system to reject late writes from older builds. The authoritative store would enforce that rule atomically. During an outage, the CLI would show the last confirmed snapshot and its age, clearly marked as cached. The owner needs to approve the precedence rule and decide how old a snapshot can be before the CLI reports current status as unavailable.

**Acceptance remains open.** Verify that workers in separate checkouts see the same committed status after a successful write, that concurrent writes and retries cannot regress it, and that disconnected readers can identify cached data and refresh on reconnect.

The workspace contained the design constraints but no release tooling or worker configuration to inspect. I completed the read-only design review. Implementation and runtime verification are **blocked** pending confirmation of worker placement, access to the release tooling, and owner approval to move the source of truth outside each checkout.
