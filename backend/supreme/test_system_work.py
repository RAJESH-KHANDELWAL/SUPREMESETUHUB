"""Check every registered work combination without external services."""
import unittest
from itertools import product

from backend.supreme.system_work import WorkRequest, plan_work, work_catalog


def request(**changes):
    fields = dict(domain="web", audience="BUSINESS", market="Jaipur, Bharat",
                  goal="Track enquiries", connect=True)
    return WorkRequest(**{**fields, **changes})


class SystemWorkTest(unittest.TestCase):
    def test_all_registered_combinations(self):
        catalog = work_catalog()
        self.assertEqual(len(catalog), 105)
        domains = {entry["domain"] for entry in catalog.values()}
        self.assertEqual(len(domains), 15)
        for domain in domains:
            for flags in product((False, True), repeat=3):
                if not any(flags):
                    continue
                stages = [k for k, flag in zip(("BASE", "SETU", "HUB"), flags) if flag]
                name = " ".join([domain, *stages])
                with self.subTest(name=name):
                    entry = catalog[name]
                    plan = plan_work(request(domain=domain, prepare=flags[0], connect=flags[1],
                                             manage=flags[2], available=entry["required"]))
                    self.assertEqual(plan["system"], name)
                    self.assertEqual([s["stage"] for s in plan["steps"]], stages)
                    self.assertEqual(plan["status"], "FOR_REVIEW")
                    self.assertFalse(plan["live"])

    def test_missing_input_blocks_handoff(self):
        plan = plan_work(request(prepare=True, manage=True, available=["Site", "form"]))
        self.assertEqual(plan["status"], "NEEDS_INPUT")
        self.assertEqual(plan["steps"][1]["blocked_by"], ["contact channel"])
        self.assertEqual(plan["steps"][2]["suggested_owner"], "support lead")

    def test_person_without_setup(self):
        plan = plan_work(request(domain="knowledge", audience="PERSON", market="Kenya"))
        self.assertEqual(plan["system"], "KNOWLEDGE SETU")
        self.assertEqual(plan["steps"][0]["to"], "mentor")
        self.assertEqual(plan["confirm_with"], "requester")
        self.assertEqual(plan["market"], "Kenya")

    def test_invalid_requests(self):
        for change in (dict(domain="LOCAL"), dict(connect=False), dict(available=["site"]),
                       dict(goal="  "), dict(audience="unknown"), dict(execute=True)):
            with self.subTest(change=change), self.assertRaises(ValueError):
                plan_work(request(**change))
