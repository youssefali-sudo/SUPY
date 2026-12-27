# SUPY release metadata validation

`release_manifest.py` provides a fail-closed pre-install validation primitive.

It checks required fields, strict numeric version ordering, minimum installed
version, release channel, canonical security patch date, exact board identity,
artifact byte length, and SHA-256 digest.

## Critical security boundary

A matching SHA-256 digest proves only that the supplied bytes match the digest
in the supplied manifest. It does **not** authenticate who published either
one. The validator deliberately returns `publisher_authenticated: false` and
`installation_permitted: false`. No installer, partition writer, updater
daemon, signing-key store, or rollback mechanism is implemented here.

Before OTA can be enabled, SUPY still needs a reviewed signature scheme
(e.g. a well-supported Ed25519 implementation), protected trust-root/key
rotation, signed metadata, rollback protection, atomic A/B or equivalent
recovery design, and device-specific boot/recovery qualification.

## Test

`python -m unittest discover -s tests -p 'test_release_manifest.py' -v`
