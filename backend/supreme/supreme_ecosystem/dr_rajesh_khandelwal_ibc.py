"""SUPREME ECOSYSTEM view of the canonical DR RAJESH KHANDELWAL IBC identity."""
from copy import deepcopy

from ..dr_rajesh_khandelwal_ibc import get_identity as get_supreme_identity
from .brand_identity import DR_RAJESH_KHANDELWAL_IBC_BRAND

# Shared identity data comes from Backend SUPREME; ecosystem taxonomy is layered on top.
IDENTITY = get_supreme_identity()
IDENTITY.update(deepcopy(DR_RAJESH_KHANDELWAL_IBC_BRAND))
IDENTITY["scope"] = "SUPREME_ECOSYSTEM"


def get_identity() -> dict:
    """Return an isolated SUPREME ECOSYSTEM view of the canonical identity."""
    return deepcopy(IDENTITY)
