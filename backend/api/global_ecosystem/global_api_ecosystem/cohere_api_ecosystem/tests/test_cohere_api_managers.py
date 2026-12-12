import importlib
import unittest

BASE="backend.api.global_ecosystem.global_api_ecosystem.cohere_api_ecosystem"
EXPECTED={
 "cohere_command_api_ecosystem":("CHAT","/v2/chat"),
 "cohere_embed_api_ecosystem":("EMBED","/v2/embed"),
 "cohere_rerank_api_ecosystem":("RERANK","/v2/rerank"),
 "cohere_parse_api_ecosystem":("PARSE","/v2/parse"),
 "cohere_audio_transcriptions_api_ecosystem":("AUDIO_TRANSCRIPTIONS","/v2/audio/transcriptions"),
}
class CohereApiManagerTests(unittest.TestCase):
 def test_provider_manager_has_five_documented_families(self):
  m=importlib.import_module(f"{BASE}.manager").get_manager()
  self.assertEqual(len(m["api_families"]),5)
  self.assertFalse(m["live_connection_verified"])
 def test_each_documented_family_manager(self):
  for package,(family,endpoint) in EXPECTED.items():
   with self.subTest(package=package):
    result=importlib.import_module(f"{BASE}.{package}.manager").get_manager()
    self.assertEqual(result["api_family"],family)
    self.assertEqual(result["endpoint"],endpoint)
    self.assertFalse(result["live_connection_verified"])
if __name__=="__main__":
 unittest.main()
