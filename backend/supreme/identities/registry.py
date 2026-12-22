"""Canonical registry for the four primary SUPREME owner identities.

The dictionary order is the user's canonical public-profile order.
The separate personal-brand variant is excluded.
"""
from ..dr_rajesh_khandelwal_ibc import IDENTITY as DR_RAJESH_KHANDELWAL_IBC
from ..dr_rajesh_khandelwal_ibc_official import IDENTITY as DR_RAJESH_KHANDELWAL_IBC_OFFICIAL
from ..rajesh_khandelwal_official import IDENTITY as RAJESH_KHANDELWAL_OFFICIAL
from ..rajesh_khandelwal import IDENTITY as RAJESH_KHANDELWAL

IDENTITIES = {
    "dr_rajesh_khandelwal_ibc": DR_RAJESH_KHANDELWAL_IBC,
    "dr_rajesh_khandelwal_ibc_official": DR_RAJESH_KHANDELWAL_IBC_OFFICIAL,
    "rajesh_khandelwal_official": RAJESH_KHANDELWAL_OFFICIAL,
    "rajesh_khandelwal": RAJESH_KHANDELWAL,
}

__all__ = ["IDENTITIES"]
