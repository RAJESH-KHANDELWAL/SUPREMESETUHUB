"""Nested compatibility entry point for the canonical SUPREME identity."""
from copy import deepcopy

from ...dr_rajesh_khandelwal_ibc import get_identity as get_supreme_identity
from ..brand_identity import DR_RAJESH_KHANDELWAL_IBC_BRAND

IDENTITY = get_supreme_identity()
IDENTITY.update(deepcopy(DR_RAJESH_KHANDELWAL_IBC_BRAND))
IDENTITY["scope"] = "SUPREME_ECOSYSTEM"


def get_identity() -> dict:
    return deepcopy(IDENTITY)
