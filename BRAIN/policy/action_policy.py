"""Fail-closed policy gate for model-proposed SUPY actions. It never executes actions."""
from __future__ import annotations
from dataclasses import dataclass
from enum import Enum

class Decision(str, Enum):
    ALLOW = "allow"
    REQUIRE_CONFIRMATION = "require_confirmation"
    DENY = "deny"

@dataclass(frozen=True)
class ActionProposal:
    action: str
    target: str
    requested_by: str = "brain"
    user_confirmed: bool = False

@dataclass(frozen=True)
class PolicyResult:
    decision: Decision
    reason: str

_AUTO_ALLOW = {("open_app", "supy.notes"), ("open_app", "supy.settings"), ("show_screen", "settings.display")}
_CONFIRM = {("create_note", "supy.notes"), ("delete_note", "supy.notes"), ("change_preference", "user.preference")}
_DENY_ACTIONS = {"run_shell", "install_package", "flash_firmware", "change_boot_config", "read_private_data", "export_credentials", "grant_permission", "disable_security", "modify_system_partition"}

def evaluate(proposal: ActionProposal) -> PolicyResult:
    if not isinstance(proposal, ActionProposal):
        return PolicyResult(Decision.DENY, "invalid_proposal_type")
    if proposal.requested_by != "brain":
        return PolicyResult(Decision.DENY, "untrusted_proposal_origin")
    if not proposal.action or not proposal.target:
        return PolicyResult(Decision.DENY, "missing_action_or_target")
    if proposal.action in _DENY_ACTIONS:
        return PolicyResult(Decision.DENY, "prohibited_system_action")
    key = (proposal.action, proposal.target)
    if key in _AUTO_ALLOW:
        return PolicyResult(Decision.ALLOW, "explicit_low_risk_allowlist")
    if key in _CONFIRM:
        if proposal.user_confirmed:
            return PolicyResult(Decision.ALLOW, "user_confirmation_recorded")
        return PolicyResult(Decision.REQUIRE_CONFIRMATION, "explicit_user_confirmation_required")
    return PolicyResult(Decision.DENY, "action_not_allowlisted")
