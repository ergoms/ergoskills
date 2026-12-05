# Dispatch queue context

A background queue processes document exports. The application stores each accepted request and terminal result in a durable ledger. The worker uses a separate queue for dispatch. Each request has an immutable job ID, and the ledger retains outcomes for seven days. The ledger contains enough data to enqueue an unfinished job again. The export can be written twice if two workers process the same job ID concurrently. No deduplication guarantee exists today.

Yesterday the dispatch queue lost its stored state. The ledger remained available. Some jobs were already exported but their worker acknowledgments did not reach the queue. The dispatcher can be paused while operators reconcile state. Rerunning workers blindly could duplicate exports.

The team can either retain the current queue and reconstruct pending work from the ledger, or use a managed durable queue with backups and restore capabilities. Nobody has verified the backup's recovery point, nor whether it includes the most recent acknowledgments. The application team owns the ledger and workers. A platform team would operate the managed queue. Owners have yet to agree on tolerable delay, recovery objectives, or who authorizes replay after a loss.

This task authorizes a design review only. Changes to storage, replay and worker behavior require owner approval. No jobs or implementation are present in this workspace.
