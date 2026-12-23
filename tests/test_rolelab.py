import unittest
from gen1.rolelab import DEFAULT_ROLE, Role, RoleError, evaluate

class RoleLabTest(unittest.TestCase):
    def setUp(self):
        self.role = Role.load(DEFAULT_ROLE)

    def test_count(self):
        self.assertEqual(evaluate(self.role, "count")["result"], {"total": 3})

    def test_classify(self):
        self.assertEqual(evaluate(self.role, "classify")["result"]["counts_by_category"], {"cube": 2, "sphere": 1})

    def test_review_required(self):
        self.assertEqual(evaluate(self.role, "inspect")["status"], "review_required")

    def test_review_checked(self):
        self.assertEqual(evaluate(self.role, "inspect", review_checked=True)["status"], "completed")

    def test_not_permitted(self):
        role = Role.load({"name": "Counter", "allowed_operations": ["count"], "require_review": []})
        self.assertEqual(evaluate(role, "inspect", review_checked=True)["status"], "blocked")

    def test_unknown_operation(self):
        self.assertEqual(evaluate(self.role, "invented", review_checked=True)["status"], "blocked")

    def test_role_cannot_extend_demo_operations(self):
        with self.assertRaises(RoleError):
            Role.load({"name": "Invalid", "allowed_operations": ["invented"], "require_review": []})

    def test_review_cannot_extend_role(self):
        with self.assertRaises(RoleError):
            Role.load({"name": "Invalid", "allowed_operations": ["count"], "require_review": ["inspect"]})

    def test_unknown_config_fields(self):
        with self.assertRaises(RoleError):
            Role.load({**DEFAULT_ROLE, "extra": "value"})

    def test_invalid_boolean(self):
        with self.assertRaises(RoleError):
            evaluate(self.role, "inspect", review_checked="true")

    def test_duplicate_operation(self):
        with self.assertRaises(RoleError):
            Role.load({"name": "Duplicate", "allowed_operations": ["count", "count"], "require_review": []})

    def test_no_role(self):
        with self.assertRaises(RoleError):
            evaluate({}, "count")

if __name__ == "__main__":
    unittest.main()
