"""Standard-library tests for shared non-explicit fictional world metadata."""
import importlib.util
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
BACKEND = ROOT.parents[2]

def load(area, filename):
    path = ROOT / area / "global_ecosystem" / f"global_{area}_ecosystem" / filename
    spec = importlib.util.spec_from_file_location(f"mahal_test_{area}", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module

class FoundationTest(unittest.TestCase):
    def test_configuration(self):
        self.assertEqual(load("core", "core_configuration.py").DEFAULT_CONFIGURATION.college_minimum_age, 20)

    def test_college(self):
        c = load("education", "education_model.py").CollegeProfile
        self.assertEqual(c("one", 20, "Fictional College", "Arts").age, 20)
        with self.assertRaises(ValueError):
            c("one", 19, "Fictional College", "Arts")

    def test_unique_names(self):
        m = load("character", "character_identity.py")
        one = m.CharacterIdentity("one", "Ari", "mukti_mahal")
        two = m.CharacterIdentity("two", "Bela", "model_mahal")
        m.validate_identities((one, two))
        with self.assertRaises(ValueError):
            m.validate_identities((one, m.CharacterIdentity("other", " ARI ", "model_mahal")))

    def test_family(self):
        c = load("family", "family_household.py").JointHousehold
        c("family", "mukti_mahal", ("parent", "son", "daughter"), "son", "daughter")
        with self.assertRaises(ValueError):
            c("family", "mukti_mahal", ("son",), "son", "son")

    def test_career(self):
        m = load("career", "career_model.py")
        self.assertEqual(m.CareerProfile(m.CareerSector.ONLINE_BUSINESS, "Owner", ("Grow",)).occupation, "Owner")
        with self.assertRaises(ValueError):
            m.CareerProfile(m.CareerSector.ARTS, "")

    def test_clothing(self):
        c = load("clothing", "clothing_model.py").ClothingPreference
        self.assertEqual(c("one", ("kurta",), ("jacket",)).adopted_styles, ("jacket",))
        with self.assertRaises(ValueError):
            c("one", ())

    def test_locale(self):
        m = load("language", "language_catalog.py")
        self.assertEqual(m.resolve_locale("hi_in"), "hi-IN")
        self.assertEqual(m.resolve_locale("unsupported"), "hi-IN")

    def test_palace_profiles(self):
        for palace in ("mukti_mahal", "model_mahal", "supreme_mahal"):
            path = BACKEND / palace / "global_ecosystem" / f"global_{palace}_ecosystem" / "core/global_ecosystem/global_core_ecosystem/palace_profile.json"
            profile = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(profile["palace_id"], palace)
            self.assertEqual(profile["main_college_character_minimum_age"], 20)

if __name__ == "__main__":
    unittest.main()
