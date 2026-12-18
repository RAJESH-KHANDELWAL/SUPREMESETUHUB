"""Integrity tests for the canonical YOUTAG dual-app registry."""
import importlib.util
from pathlib import Path
import unittest

REPO_ROOT = Path(__file__).resolve().parents[2]
MANAGER_PATH = (
    REPO_ROOT
    / "backend/core/global_ecosystem/global_core_ecosystem/"
    / "global_bada_business_core_ecosystem/"
    / "global_network_marketing_direct_selling_business_core_ecosystem/"
    / "global_youtag_business_core_ecosystem/manager.py"
)
SPEC = importlib.util.spec_from_file_location("youtag_manager", MANAGER_PATH)
if SPEC is None or SPEC.loader is None:
    raise ImportError(f"Cannot load YOUTAG manager from {MANAGER_PATH}")
youtag_manager = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(youtag_manager)


class YoutagRegistryTests(unittest.TestCase):
    def test_owner_profile_is_canonical(self):
        owner = youtag_manager.get_owner_profile()
        self.assertEqual(str(owner["member_id"]), "2043272")
        self.assertIn("wellness_business", owner["referral_links"])
        self.assertIn("recharge_bill_payment", owner["referral_links"])

    def test_team_registry_has_sixteen_unique_members(self):
        members = youtag_manager.get_team_members()
        self.assertEqual(len(members), 16)
        member_ids = [str(member["member_id"]) for member in members]
        self.assertEqual(len(member_ids), len(set(member_ids)))

    def test_both_app_channels_have_distinct_package_ids(self):
        wellness = youtag_manager.get_app_config("wellness_business")
        recharge = youtag_manager.get_app_config("recharge_bill_payment")
        self.assertEqual(wellness["package_id"], "com.youtagindia.business")
        self.assertEqual(recharge["package_id"], "app.youtagindia.com")
        self.assertNotEqual(wellness["package_id"], recharge["package_id"])

    def test_member_links_use_their_own_member_id_and_correct_app(self):
        for member in youtag_manager.get_team_members():
            member_id = str(member["member_id"])
            wellness = youtag_manager.get_referral_link(member_id, "wellness_business")
            recharge = youtag_manager.get_referral_link(member_id, "recharge_bill_payment")
            self.assertIn(f"utm_campaign%3D{member_id}", wellness)
            self.assertIn(f"utm_campaign%3D{member_id}", recharge)
            self.assertIn("details?id=com.youtagindia.business", wellness)
            self.assertIn("details?id=app.youtagindia.com", recharge)

    def test_registry_integrity(self):
        self.assertEqual(youtag_manager.validate_registry(), [])


if __name__ == "__main__":
    unittest.main()
