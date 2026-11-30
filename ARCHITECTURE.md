# KodDapter architecture

The browser connects to a single web origin. Nginx serves the React bundle and proxies /api to FastAPI. PostgreSQL owns accounts, sessions, lecture completion, workspaces, package pins, submissions and policies. Redis carries RQ jobs identified by database IDs. The API takes a per-student row lock before admitting work. Workers serialize each student's jobs. Drafts and submitted snapshots are separate.

The worker loads instructor-authored JSON cases. For each case it asks a private runner to start a fresh Python container with only source files, an entry point and JSON arguments. The expected answer and grading weights stay in the worker. Console output and the value returned by a function are data. The worker compares values recursively and calculates grades. Each case has independent resource limits.

Library changes rebuild the entire requested set in bounded temporary storage. A successful installation publishes a new volume. Jobs retain their environment identifier for reproducibility. Only the disposable installer and the fixed package proxy share the installation network.

The Docker socket grants host-level authority. Use a dedicated disposable Linux VM for the runner daemon, rootless Docker or user namespace remapping, patched kernels, default seccomp and an enforced LSM. Keep the runner endpoint on a private authenticated network. Never deploy alongside unrelated host workloads. See https://docs.docker.com/engine/security/.
