import unittest
from contextlib import closing

from editorial.demo import create_db, reconcile, reserve
from policy.demo import search, inspect_notice


class WorkflowTests(unittest.TestCase):
    def test_search(self):
        self.assertEqual(len(search("参保 登记")), 2)
        self.assertEqual(search("   "), [])

    def test_citation(self):
        first, second = search("参保 登记")
        self.assertEqual(inspect_notice(first)["source"], first.url)
        self.assertEqual(inspect_notice(first)["quote"], first.text)
        self.assertIsNone(inspect_notice(second)["quote"])

    def test_approval(self):
        with closing(create_db()) as db:
            self.assertFalse(reserve(db, "a", "日报", False))
            self.assertTrue(reserve(db, "a", "日报", True))

    def test_missing_receipt(self):
        with closing(create_db()) as db:
            self.assertTrue(reserve(db, "a", "日报", True))
            self.assertEqual(reconcile(db, "a", False), "pending")
            self.assertFalse(reserve(db, "a", "深读", True))
            self.assertEqual(reconcile(db, "a", True), "published")
            self.assertFalse(reserve(db, "a", "日报", True))
            self.assertTrue(reserve(db, "b", "日报", True))


if __name__ == "__main__":
    unittest.main()
