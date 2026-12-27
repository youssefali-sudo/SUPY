# SUPY BRAIN

The first executable component is the fail-closed action policy gate in
[policy/action_policy.py](policy/action_policy.py). It validates model-proposed
actions against a narrow allowlist, requires confirmation for note mutations,
and denies unknown or privileged actions. It never executes commands or grants
permissions.

No language model, speech engine, or device-control integration is bundled yet.
Model/runtime selection remains independent from trusted authorization code.
