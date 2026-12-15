"""Read-only UN ISIC Rev.4 section reference for Entity Relationships CORE."""
from __future__ import annotations

from typing import Any

CLASSIFICATION_ID = "UNSD-ISIC-REV4"
CLASSIFICATION_NAME = "International Standard Industrial Classification of All Economic Activities, Revision 4"
CUSTODIAN = "United Nations Statistics Division"
SOURCE_URL = "https://unstats.un.org/unsd/classifications/business-trade/desc/ISIC_Rev_4_publication/ISIC_Rev_4_publication.pdf"
CLASSIFICATION_URL = "https://unstats.un.org/unsd/classifications/unsdclassifications"

_SECTIONS: tuple[dict[str, str], ...] = (
    {"code": "A", "division_range": "01-03", "name": "Agriculture, forestry and fishing"},
    {"code": "B", "division_range": "05-09", "name": "Mining and quarrying"},
    {"code": "C", "division_range": "10-33", "name": "Manufacturing"},
    {"code": "D", "division_range": "35", "name": "Electricity, gas, steam and air conditioning supply"},
    {"code": "E", "division_range": "36-39", "name": "Water supply; sewerage, waste management and remediation activities"},
    {"code": "F", "division_range": "41-43", "name": "Construction"},
    {"code": "G", "division_range": "45-47", "name": "Wholesale and retail trade; repair of motor vehicles and motorcycles"},
    {"code": "H", "division_range": "49-53", "name": "Transportation and storage"},
    {"code": "I", "division_range": "55-56", "name": "Accommodation and food service activities"},
    {"code": "J", "division_range": "58-63", "name": "Information and communication"},
    {"code": "K", "division_range": "64-66", "name": "Financial and insurance activities"},
    {"code": "L", "division_range": "68", "name": "Real estate activities"},
    {"code": "M", "division_range": "69-75", "name": "Professional, scientific and technical activities"},
    {"code": "N", "division_range": "77-82", "name": "Administrative and support service activities"},
    {"code": "O", "division_range": "84", "name": "Public administration and defence; compulsory social security"},
    {"code": "P", "division_range": "85", "name": "Education"},
    {"code": "Q", "division_range": "86-88", "name": "Human health and social work activities"},
    {"code": "R", "division_range": "90-93", "name": "Arts, entertainment and recreation"},
    {"code": "S", "division_range": "94-96", "name": "Other service activities"},
    {"code": "T", "division_range": "97-98", "name": "Activities of households as employers; undifferentiated goods- and services-producing activities of households for own use"},
    {"code": "U", "division_range": "99", "name": "Activities of extraterritorial organizations and bodies"},
)


def list_sections() -> list[dict[str, str]]:
    """Return all 21 official broad sections as defensive copies."""
    return [dict(item) for item in _SECTIONS]


def get_section(code: str) -> dict[str, str] | None:
    """Look up a section by its letter code (case-insensitive)."""
    normalized = str(code).strip().upper()
    for item in _SECTIONS:
        if item["code"] == normalized:
            return dict(item)
    return None


def source_summary() -> dict[str, Any]:
    return {
        "classification_id": CLASSIFICATION_ID,
        "name": CLASSIFICATION_NAME,
        "custodian": CUSTODIAN,
        "version": "Rev.4",
        "broad_section_count": len(_SECTIONS),
        "detail_level": "SECTION",
        "coverage_status": "ALL_21_BROAD_SECTIONS; DIVISION_GROUP_CLASS_EXPANSION_PENDING",
        "is_universal_entity_taxonomy": False,
        "source_url": SOURCE_URL,
        "classification_url": CLASSIFICATION_URL,
    }


def status() -> dict[str, Any]:
    return {
        "success": True,
        "owner": "CORE",
        "classification_id": CLASSIFICATION_ID,
        "implementation_status": "REFERENCE_DATA_CURATED",
        "read_only": True,
        "section_count": len(_SECTIONS),
        "source_attributed": True,
        "complete_detailed_hierarchy": False,
    }
