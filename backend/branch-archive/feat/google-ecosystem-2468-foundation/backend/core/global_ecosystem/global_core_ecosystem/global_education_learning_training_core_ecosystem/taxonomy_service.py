"""Canonical read-only education taxonomy operations."""
from .domain_catalog import list_domains, get_domain
from .subdomain_catalog import list_subdomains, get_subdomain
from .learning_stages import list_learning_stages
from .delivery_modes import list_delivery_modes
from .assessment_catalog import list_assessment_types
from .qualification_catalog import list_qualification_types
from .institution_catalog import list_institution_types
from .competency_catalog import list_competencies
from .standards_catalog import get_standards
from .alphabetical_index import list_alphabetical_index

def search_taxonomy(query):
    term = query.strip().casefold()
    if not term: return []
    matches=[]
    for domain in list_domains():
        if term in domain["domain_id"] or term in domain["name"].casefold() or term in domain["description"].casefold():
            matches.append({"type":"DOMAIN", **domain})
    for item in list_subdomains():
        if term in item["subdomain_id"] or term in item["name"].casefold() or term in item["description"].casefold():
            matches.append({"type":"SUBDOMAIN", **item})
    return matches

def get_taxonomy_summary():
    domains=list_domains(); subs=list_subdomains()
    return {"domain_count":len(domains),"subdomain_count":len(subs),"learning_stage_count":len(list_learning_stages()),"delivery_mode_count":len(list_delivery_modes()),"assessment_type_count":len(list_assessment_types()),"qualification_type_count":len(list_qualification_types()),"institution_type_count":len(list_institution_types()),"competency_count":len(list_competencies()),"alphabetical_index_letters":len(list_alphabetical_index()),"execution_enabled":False,"live_data_verified":False}
