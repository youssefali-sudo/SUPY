# SUPY CLOUD

The first executable component is [the offline outbox](sync/offline_queue.py),
a SQLite-backed local queue with bounded payloads, idempotent event identifiers,
and explicit acknowledgement.

It performs no network requests and is not a cloud backend, backup system,
remote storage service, or encryption layer. Authenticated transport, tenant
authorization, TLS, encryption, key management, retention, deletion and audit
controls remain separate implementation work.

Essential device functions must remain available while cloud services are
unreachable.
