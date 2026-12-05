I recommend a **single authoritative release-status record per release**, with each checkout retaining a last-known snapshot for offline reads. Connected workers should read the same committed record. During an outage, the command should show the cached status with its revision and age, or report that no snapshot is available.

[DEC-018](<[local path]>) gives each checkout its own `release-status.json`. The reported disagreement follows from that design. Atomic writes can protect an individual file from partial updates, but each checkout can still hold a different completed write.

| Worker setup | Storage choice | Operational tradeoff |
|---|---|---|
| All workers share one host | Host-local SQLite database | A shared file with transactional updates and no network service. The build host owns access and recovery. |
| Workers span hosts | Existing CI or release datastore, if it supports consistent reads and conditional writes | All hosts use the same record. The datastore owner handles access, availability, and recovery. |

I’d confirm worker placement before choosing the backend. In either case, I’d propose that the designated release job publish status for its release attempt, with conditional updates to prevent a delayed job from overwriting a newer attempt. The owner needs to confirm that precedence rule and specify how old an offline snapshot may be before it becomes unusable.

**Implementation is blocked on owner approval to revise DEC-018.** The workspace contained the design context but no release tooling to test. I made no changes. Once the boundary is approved, acceptance should cover two workers reading the same committed revision, a delayed writer failing to overwrite it, and an offline reader seeing a clearly labeled snapshot.
