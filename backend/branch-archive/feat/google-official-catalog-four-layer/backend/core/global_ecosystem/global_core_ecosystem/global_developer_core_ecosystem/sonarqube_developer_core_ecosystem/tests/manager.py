"""tests metadata manager for SonarQube Developer CORE."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-SONARQUBE-TESTS-CORE\",\"provider_id\":\"sonarqube\",\"module_id\":\"tests\",\"layer\":\"CORE\",\"responsibility\":\"tests metadata, contracts and policy boundaries for SonarQube.\",\"implementation_status\":\"METADATA_AND_CONTRACT_SCAFFOLD\",\"live_operations_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
