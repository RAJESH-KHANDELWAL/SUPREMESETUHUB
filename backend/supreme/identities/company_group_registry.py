"""Registry for Khandelwal Group company and companies identities."""
from ..khandelwal_group_and_company.identity import IDENTITY as KHANDELWAL_GROUP_AND_COMPANY
from ..khandelwal_group_and_company_official.identity import IDENTITY as KHANDELWAL_GROUP_AND_COMPANY_OFFICIAL
from ..khandelwal_group_and_companies.identity import IDENTITY as KHANDELWAL_GROUP_AND_COMPANIES
from ..khandelwal_group_and_companies_official.identity import IDENTITY as KHANDELWAL_GROUP_AND_COMPANIES_OFFICIAL
IDENTITIES = {
    "khandelwal_group_and_company": KHANDELWAL_GROUP_AND_COMPANY,
    "khandelwal_group_and_company_official": KHANDELWAL_GROUP_AND_COMPANY_OFFICIAL,
    "khandelwal_group_and_companies": KHANDELWAL_GROUP_AND_COMPANIES,
    "khandelwal_group_and_companies_official": KHANDELWAL_GROUP_AND_COMPANIES_OFFICIAL,
}
__all__ = ["IDENTITIES"]
