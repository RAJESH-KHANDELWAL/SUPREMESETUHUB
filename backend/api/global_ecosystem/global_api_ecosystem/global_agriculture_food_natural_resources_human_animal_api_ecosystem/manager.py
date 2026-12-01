"""Read-only discovery manager for the global Agriculture/Food/Natural Resources API ecosystem."""
from .catalog import list_api_providers, get_api_provider, list_api_families, get_api_family


class AgricultureFoodNaturalResourcesHumanAnimalApiManager:
    # Subject name mirrors the canonical Agriculture CORE; only the layer suffix differs.
    NAME = "GLOBAL AGRICULTURE FOOD & NATURAL RESOURCES HUMAN ANIMAL API ECOSYSTEM"
    SUBJECT_NAME = "GLOBAL AGRICULTURE FOOD & NATURAL RESOURCES HUMAN ANIMAL"
    CORE_ECOSYSTEM_ID = "GLOBAL-AGRICULTURE-FOOD-NATURAL-RESOURCES-HUMAN-ANIMAL-CORE-ECOSYSTEM"
    ECOSYSTEM_ID = "GLOBAL-AGRICULTURE-FOOD-NATURAL-RESOURCES-HUMAN-ANIMAL-API-ECOSYSTEM"

    def status(self):
        return {
            "ecosystem_id": self.ECOSYSTEM_ID,
            "core_ecosystem_id": self.CORE_ECOSYSTEM_ID,
            "subject_name": self.SUBJECT_NAME,
            "provider_count": len(list_api_providers()),
            "api_family_count": len(list_api_families()),
            "live_connection_verified": False,
            "requests_enabled": False,
            "catalogue_only": True,
        }

    def list_providers(self):
        return list_api_providers()

    def get_provider(self, slug):
        return get_api_provider(slug)

    def list_families(self):
        return list_api_families()

    def get_family(self, provider_slug, family_slug):
        return get_api_family(provider_slug, family_slug)


def get_manager():
    return AgricultureFoodNaturalResourcesHumanAnimalApiManager()


__all__ = ["AgricultureFoodNaturalResourcesHumanAnimalApiManager", "get_manager"]
