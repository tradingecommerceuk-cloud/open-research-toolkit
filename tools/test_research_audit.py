import unittest
from research_audit import audit

class AuditTests(unittest.TestCase):
    def test_empty(self):
        self.assertIsNone(audit([])["coverage_percent"])
    def test_complete(self):
        row={"claim":"Example claim","source":"https://example.org","evidence":"Example evidence","status":"verified"}
        self.assertEqual(audit([row])["coverage_percent"],100)
    def test_missing(self):
        self.assertIn("missing_evidence",audit([{"claim":"Example"}])["findings"][0]["issues"])
    def test_unverified(self):
        row={"claim":"Example","source":"10.1234/example","evidence":"Example","status":"pending"}
        self.assertEqual(audit([row])["coverage_percent"],0)

if __name__=="__main__":
    unittest.main()
