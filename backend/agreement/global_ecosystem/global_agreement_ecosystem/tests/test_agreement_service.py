import tempfile
import unittest
from pathlib import Path

from backend.agreement.global_ecosystem.global_agreement_ecosystem.service import AgreementError, AgreementStore


class AgreementStoreTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.store = AgreementStore(Path(self.temp.name) / "agreements.db")
        self.record = self.store.create_agreement("owner", "Service Agreement", {"body": "Draft"})

    def tearDown(self):
        self.temp.cleanup()

    def test_revision_and_review_lifecycle(self):
        aid = self.record["agreement_id"]
        self.store.save_revision(aid, "owner", {"body": "Updated"})
        self.store.submit_for_review(aid, "owner")
        approved = self.store.record_approval(aid, "owner", True)
        self.assertEqual(approved["status"], "approved")
        with self.assertRaises(AgreementError):
            self.store.save_revision(aid, "owner", {"body": "Late edit"})

    def test_execution_requires_verified_evidence(self):
        aid = self.record["agreement_id"]
        self.store.submit_for_review(aid, "owner")
        self.store.record_approval(aid, "owner", True)
        with self.assertRaises(AgreementError):
            self.store.attach_execution_evidence(aid, "owner", "signing-event-1")
        executed = self.store.attach_execution_evidence(aid, "owner", "signing-event-1", verified=True)
        self.assertEqual(executed["status"], "executed")

    def test_owner_scope(self):
        with self.assertRaises(AgreementError):
            self.store.get_agreement(self.record["agreement_id"], "intruder")


if __name__ == "__main__":
    unittest.main()
