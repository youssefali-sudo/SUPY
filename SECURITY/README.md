# SUPY Security Engineering

The first executable security utility is [the hash-chained audit log](audit/hash_chain.py).
It detects modified, removed or reordered records when verified against the
chain. It is tamper-evident, not a digital signature, and cannot protect against
an attacker able to rewrite the entire file and its trusted anchor.

Production use still requires platform-owned access controls, protected
retention and an externally retained chain head. See [SECURITY.md](../SECURITY.md)
and [the threat model](../docs/SECURITY/THREAT_MODEL.md).
