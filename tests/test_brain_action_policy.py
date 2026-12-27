import unittest
from BRAIN.policy.action_policy import ActionProposal, Decision, evaluate

class BrainPolicyTests(unittest.TestCase):
    def test_allows_low_risk_navigation(self):
        self.assertEqual(evaluate(ActionProposal("open_app", "supy.notes")).decision, Decision.ALLOW)
    def test_mutations_require_confirmation(self):
        self.assertEqual(evaluate(ActionProposal("delete_note", "supy.notes")).decision, Decision.REQUIRE_CONFIRMATION)
    def test_confirmed_mutation_is_authorized_not_executed(self):
        result = evaluate(ActionProposal("delete_note", "supy.notes", user_confirmed=True))
        self.assertEqual(result.decision, Decision.ALLOW)
        self.assertEqual(result.reason, "user_confirmation_recorded")
    def test_privileged_actions_are_denied(self):
        for action in ("run_shell", "flash_firmware", "disable_security"):
            self.assertEqual(evaluate(ActionProposal(action, "system")).decision, Decision.DENY)
    def test_unknown_and_untrusted_actions_are_denied(self):
        self.assertEqual(evaluate(ActionProposal("unknown", "system")).decision, Decision.DENY)
        self.assertEqual(evaluate(ActionProposal("open_app", "supy.notes", requested_by="external")).decision, Decision.DENY)

if __name__ == "__main__":
    unittest.main()
