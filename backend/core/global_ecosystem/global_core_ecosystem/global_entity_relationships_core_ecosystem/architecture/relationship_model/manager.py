"""Relationship model metadata manager for CORE."""
from copy import deepcopy

RELATIONSHIP_TYPES = [
    {
        "predicate": "is_a",
        "label": "is a type of",
        "family": "hierarchy",
        "directed": True,
        "symmetric": False,
        "inverse": "subtype_of"
    },
    {
        "predicate": "instance_of",
        "label": "is an instance of",
        "family": "typing",
        "directed": True,
        "symmetric": False,
        "inverse": "has_instance"
    },
    {
        "predicate": "part_of",
        "label": "is part of",
        "family": "composition",
        "directed": True,
        "symmetric": True,
        "inverse": "has_part"
    },
    {
        "predicate": "has_part",
        "label": "has part",
        "family": "composition",
        "directed": True,
        "symmetric": True,
        "inverse": "part_of"
    },
    {
        "predicate": "member_of",
        "label": "is member of",
        "family": "membership",
        "directed": True,
        "symmetric": False,
        "inverse": "has_member"
    },
    {
        "predicate": "has_member",
        "label": "has member",
        "family": "membership",
        "directed": True,
        "symmetric": False,
        "inverse": "member_of"
    },
    {
        "predicate": "affiliated_with",
        "label": "is affiliated with",
        "family": "affiliation",
        "directed": False,
        "symmetric": False,
        "inverse": "affiliated_with"
    },
    {
        "predicate": "associated_with",
        "label": "is associated with",
        "family": "association",
        "directed": False,
        "symmetric": False,
        "inverse": "associated_with"
    },
    {
        "predicate": "related_to",
        "label": "is related to",
        "family": "general",
        "directed": False,
        "symmetric": False,
        "inverse": "related_to"
    },
    {
        "predicate": "parent_of",
        "label": "is parent of",
        "family": "family",
        "directed": True,
        "symmetric": False,
        "inverse": "child_of"
    },
    {
        "predicate": "child_of",
        "label": "is child of",
        "family": "family",
        "directed": True,
        "symmetric": False,
        "inverse": "parent_of"
    },
    {
        "predicate": "spouse_of",
        "label": "is spouse of",
        "family": "family",
        "directed": False,
        "symmetric": True,
        "inverse": "spouse_of"
    },
    {
        "predicate": "partner_of",
        "label": "is partner of",
        "family": "partnership",
        "directed": False,
        "symmetric": True,
        "inverse": "partner_of"
    },
    {
        "predicate": "sibling_of",
        "label": "is sibling of",
        "family": "family",
        "directed": False,
        "symmetric": True,
        "inverse": "sibling_of"
    },
    {
        "predicate": "guardian_of",
        "label": "is guardian of",
        "family": "family",
        "directed": True,
        "symmetric": False,
        "inverse": "has_guardian"
    },
    {
        "predicate": "has_guardian",
        "label": "has guardian",
        "family": "family",
        "directed": True,
        "symmetric": False,
        "inverse": "guardian_of"
    },
    {
        "predicate": "employs",
        "label": "employs",
        "family": "employment",
        "directed": True,
        "symmetric": False,
        "inverse": "employed_by"
    },
    {
        "predicate": "employed_by",
        "label": "is employed by",
        "family": "employment",
        "directed": True,
        "symmetric": False,
        "inverse": "employs"
    },
    {
        "predicate": "works_for",
        "label": "works for",
        "family": "employment",
        "directed": True,
        "symmetric": False,
        "inverse": "has_worker"
    },
    {
        "predicate": "reports_to",
        "label": "reports to",
        "family": "employment",
        "directed": True,
        "symmetric": False,
        "inverse": "manages"
    },
    {
        "predicate": "manages",
        "label": "manages",
        "family": "management",
        "directed": True,
        "symmetric": False,
        "inverse": "managed_by"
    },
    {
        "predicate": "managed_by",
        "label": "is managed by",
        "family": "management",
        "directed": True,
        "symmetric": False,
        "inverse": "manages"
    },
    {
        "predicate": "owns",
        "label": "owns",
        "family": "ownership",
        "directed": True,
        "symmetric": False,
        "inverse": "owned_by"
    },
    {
        "predicate": "owned_by",
        "label": "is owned by",
        "family": "ownership",
        "directed": True,
        "symmetric": False,
        "inverse": "owns"
    },
    {
        "predicate": "controls",
        "label": "controls",
        "family": "control",
        "directed": True,
        "symmetric": False,
        "inverse": "controlled_by"
    },
    {
        "predicate": "controlled_by",
        "label": "is controlled by",
        "family": "control",
        "directed": True,
        "symmetric": False,
        "inverse": "controls"
    },
    {
        "predicate": "beneficial_owner_of",
        "label": "is beneficial owner of",
        "family": "ownership",
        "directed": True,
        "symmetric": False,
        "inverse": "has_beneficial_owner"
    },
    {
        "predicate": "has_beneficial_owner",
        "label": "has beneficial owner",
        "family": "ownership",
        "directed": True,
        "symmetric": False,
        "inverse": "beneficial_owner_of"
    },
    {
        "predicate": "parent_company_of",
        "label": "is parent company of",
        "family": "corporate",
        "directed": True,
        "symmetric": False,
        "inverse": "subsidiary_of"
    },
    {
        "predicate": "subsidiary_of",
        "label": "is subsidiary of",
        "family": "corporate",
        "directed": True,
        "symmetric": False,
        "inverse": "parent_company_of"
    },
    {
        "predicate": "branch_of",
        "label": "is a branch of",
        "family": "corporate",
        "directed": True,
        "symmetric": False,
        "inverse": "has_branch"
    },
    {
        "predicate": "founded_by",
        "label": "was founded by",
        "family": "corporate",
        "directed": True,
        "symmetric": False,
        "inverse": "founded"
    },
    {
        "predicate": "founded",
        "label": "founded",
        "family": "corporate",
        "directed": True,
        "symmetric": False,
        "inverse": "founded_by"
    },
    {
        "predicate": "directed_by",
        "label": "is directed by",
        "family": "governance",
        "directed": True,
        "symmetric": False,
        "inverse": "directs"
    },
    {
        "predicate": "directs",
        "label": "directs",
        "family": "governance",
        "directed": True,
        "symmetric": False,
        "inverse": "directed_by"
    },
    {
        "predicate": "appointed_to",
        "label": "is appointed to",
        "family": "governance",
        "directed": True,
        "symmetric": False,
        "inverse": "appoints"
    },
    {
        "predicate": "authorized_by",
        "label": "is authorized by",
        "family": "authority",
        "directed": True,
        "symmetric": False,
        "inverse": "authorizes"
    },
    {
        "predicate": "authorizes",
        "label": "authorizes",
        "family": "authority",
        "directed": True,
        "symmetric": False,
        "inverse": "authorized_by"
    },
    {
        "predicate": "represents",
        "label": "represents",
        "family": "agency",
        "directed": True,
        "symmetric": False,
        "inverse": "represented_by"
    },
    {
        "predicate": "represented_by",
        "label": "is represented by",
        "family": "agency",
        "directed": True,
        "symmetric": False,
        "inverse": "represents"
    },
    {
        "predicate": "acts_on_behalf_of",
        "label": "acts on behalf of",
        "family": "agency",
        "directed": True,
        "symmetric": False,
        "inverse": "has_agent"
    },
    {
        "predicate": "contracts_with",
        "label": "contracts with",
        "family": "contractual",
        "directed": False,
        "symmetric": True,
        "inverse": "contracts_with"
    },
    {
        "predicate": "party_to",
        "label": "is party to",
        "family": "contractual",
        "directed": False,
        "symmetric": True,
        "inverse": "party_to"
    },
    {
        "predicate": "licenses_to",
        "label": "licenses to",
        "family": "licensing",
        "directed": True,
        "symmetric": False,
        "inverse": "licensed_by"
    },
    {
        "predicate": "licensed_by",
        "label": "is licensed by",
        "family": "licensing",
        "directed": True,
        "symmetric": False,
        "inverse": "licenses_to"
    },
    {
        "predicate": "provides_to",
        "label": "provides to",
        "family": "service",
        "directed": True,
        "symmetric": False,
        "inverse": "provided_by"
    },
    {
        "predicate": "provided_by",
        "label": "is provided by",
        "family": "service",
        "directed": True,
        "symmetric": False,
        "inverse": "provides_to"
    },
    {
        "predicate": "supplies_to",
        "label": "supplies to",
        "family": "supply_chain",
        "directed": True,
        "symmetric": False,
        "inverse": "supplied_by"
    },
    {
        "predicate": "supplied_by",
        "label": "is supplied by",
        "family": "supply_chain",
        "directed": True,
        "symmetric": False,
        "inverse": "supplies_to"
    },
    {
        "predicate": "buys_from",
        "label": "buys from",
        "family": "commerce",
        "directed": True,
        "symmetric": False,
        "inverse": "sells_to"
    },
    {
        "predicate": "sells_to",
        "label": "sells to",
        "family": "commerce",
        "directed": True,
        "symmetric": False,
        "inverse": "buys_from"
    },
    {
        "predicate": "distributes_for",
        "label": "distributes for",
        "family": "distribution",
        "directed": True,
        "symmetric": False,
        "inverse": "distributed_by"
    },
    {
        "predicate": "publishes",
        "label": "publishes",
        "family": "publishing",
        "directed": True,
        "symmetric": False,
        "inverse": "published_by"
    },
    {
        "predicate": "published_by",
        "label": "is published by",
        "family": "publishing",
        "directed": True,
        "symmetric": False,
        "inverse": "publishes"
    },
    {
        "predicate": "authored_by",
        "label": "is authored by",
        "family": "authorship",
        "directed": True,
        "symmetric": False,
        "inverse": "authored"
    },
    {
        "predicate": "authored",
        "label": "authored",
        "family": "authorship",
        "directed": True,
        "symmetric": False,
        "inverse": "authored_by"
    },
    {
        "predicate": "sponsors",
        "label": "sponsors",
        "family": "sponsorship",
        "directed": True,
        "symmetric": False,
        "inverse": "sponsored_by"
    },
    {
        "predicate": "sponsored_by",
        "label": "is sponsored by",
        "family": "sponsorship",
        "directed": True,
        "symmetric": False,
        "inverse": "sponsors"
    },
    {
        "predicate": "funds",
        "label": "funds",
        "family": "finance",
        "directed": True,
        "symmetric": False,
        "inverse": "funded_by"
    },
    {
        "predicate": "funded_by",
        "label": "is funded by",
        "family": "finance",
        "directed": True,
        "symmetric": False,
        "inverse": "funds"
    },
    {
        "predicate": "invests_in",
        "label": "invests in",
        "family": "finance",
        "directed": True,
        "symmetric": False,
        "inverse": "invested_by"
    },
    {
        "predicate": "invested_by",
        "label": "is invested in by",
        "family": "finance",
        "directed": True,
        "symmetric": False,
        "inverse": "invests_in"
    },
    {
        "predicate": "lends_to",
        "label": "lends to",
        "family": "finance",
        "directed": True,
        "symmetric": False,
        "inverse": "borrows_from"
    },
    {
        "predicate": "borrows_from",
        "label": "borrows from",
        "family": "finance",
        "directed": True,
        "symmetric": False,
        "inverse": "lends_to"
    },
    {
        "predicate": "guarantees",
        "label": "guarantees",
        "family": "finance",
        "directed": True,
        "symmetric": False,
        "inverse": "guaranteed_by"
    },
    {
        "predicate": "guaranteed_by",
        "label": "is guaranteed by",
        "family": "finance",
        "directed": True,
        "symmetric": False,
        "inverse": "guarantees"
    },
    {
        "predicate": "pays_to",
        "label": "pays to",
        "family": "payment",
        "directed": True,
        "symmetric": False,
        "inverse": "paid_by"
    },
    {
        "predicate": "paid_by",
        "label": "is paid by",
        "family": "payment",
        "directed": True,
        "symmetric": False,
        "inverse": "pays_to"
    },
    {
        "predicate": "insured_by",
        "label": "is insured by",
        "family": "insurance",
        "directed": True,
        "symmetric": False,
        "inverse": "insures"
    },
    {
        "predicate": "insures",
        "label": "insures",
        "family": "insurance",
        "directed": True,
        "symmetric": False,
        "inverse": "insured_by"
    },
    {
        "predicate": "enrolled_in",
        "label": "is enrolled in",
        "family": "education",
        "directed": True,
        "symmetric": False,
        "inverse": "has_learner"
    },
    {
        "predicate": "teaches_at",
        "label": "teaches at",
        "family": "education",
        "directed": True,
        "symmetric": False,
        "inverse": "has_teacher"
    },
    {
        "predicate": "accredited_by",
        "label": "is accredited by",
        "family": "education",
        "directed": True,
        "symmetric": False,
        "inverse": "accredits"
    },
    {
        "predicate": "treats",
        "label": "treats",
        "family": "healthcare",
        "directed": True,
        "symmetric": False,
        "inverse": "treated_by"
    },
    {
        "predicate": "treated_by",
        "label": "is treated by",
        "family": "healthcare",
        "directed": True,
        "symmetric": False,
        "inverse": "treats"
    },
    {
        "predicate": "referred_to",
        "label": "is referred to",
        "family": "healthcare",
        "directed": True,
        "symmetric": False,
        "inverse": "receives_referral_from"
    },
    {
        "predicate": "regulated_by",
        "label": "is regulated by",
        "family": "regulation",
        "directed": True,
        "symmetric": False,
        "inverse": "regulates"
    },
    {
        "predicate": "regulates",
        "label": "regulates",
        "family": "regulation",
        "directed": True,
        "symmetric": False,
        "inverse": "regulated_by"
    },
    {
        "predicate": "registered_with",
        "label": "is registered with",
        "family": "registration",
        "directed": True,
        "symmetric": False,
        "inverse": "registers"
    },
    {
        "predicate": "verified_by",
        "label": "is verified by",
        "family": "verification",
        "directed": True,
        "symmetric": False,
        "inverse": "verifies"
    },
    {
        "predicate": "verifies",
        "label": "verifies",
        "family": "verification",
        "directed": True,
        "symmetric": False,
        "inverse": "verified_by"
    },
    {
        "predicate": "issued_by",
        "label": "is issued by",
        "family": "credential",
        "directed": True,
        "symmetric": False,
        "inverse": "issues"
    },
    {
        "predicate": "issues",
        "label": "issues",
        "family": "credential",
        "directed": True,
        "symmetric": False,
        "inverse": "issued_by"
    },
    {
        "predicate": "located_in",
        "label": "is located in",
        "family": "geospatial",
        "directed": True,
        "symmetric": False,
        "inverse": "contains_location"
    },
    {
        "predicate": "operates_at",
        "label": "operates at",
        "family": "geospatial",
        "directed": True,
        "symmetric": False,
        "inverse": "operated_by"
    },
    {
        "predicate": "hosts",
        "label": "hosts",
        "family": "hosting",
        "directed": True,
        "symmetric": False,
        "inverse": "hosted_by"
    },
    {
        "predicate": "hosted_by",
        "label": "is hosted by",
        "family": "hosting",
        "directed": True,
        "symmetric": False,
        "inverse": "hosts"
    },
    {
        "predicate": "transports",
        "label": "transports",
        "family": "logistics",
        "directed": True,
        "symmetric": False,
        "inverse": "transported_by"
    },
    {
        "predicate": "delivered_to",
        "label": "is delivered to",
        "family": "logistics",
        "directed": True,
        "symmetric": False,
        "inverse": "receives_delivery_from"
    },
    {
        "predicate": "maintains",
        "label": "maintains",
        "family": "asset",
        "directed": True,
        "symmetric": False,
        "inverse": "maintained_by"
    },
    {
        "predicate": "built_by",
        "label": "is built by",
        "family": "engineering",
        "directed": True,
        "symmetric": False,
        "inverse": "builds"
    },
    {
        "predicate": "designed_by",
        "label": "is designed by",
        "family": "engineering",
        "directed": True,
        "symmetric": False,
        "inverse": "designs"
    },
    {
        "predicate": "connected_to",
        "label": "is connected to",
        "family": "technology",
        "directed": False,
        "symmetric": True,
        "inverse": "connected_to"
    },
    {
        "predicate": "integrates_with",
        "label": "integrates with",
        "family": "technology",
        "directed": False,
        "symmetric": True,
        "inverse": "integrates_with"
    },
    {
        "predicate": "uses",
        "label": "uses",
        "family": "provenance",
        "directed": True,
        "symmetric": False,
        "inverse": "used_by"
    },
    {
        "predicate": "used_by",
        "label": "is used by",
        "family": "provenance",
        "directed": True,
        "symmetric": False,
        "inverse": "uses"
    },
    {
        "predicate": "generated_by",
        "label": "was generated by",
        "family": "provenance",
        "directed": True,
        "symmetric": False,
        "inverse": "generated"
    },
    {
        "predicate": "derived_from",
        "label": "was derived from",
        "family": "provenance",
        "directed": True,
        "symmetric": False,
        "inverse": "derived"
    },
    {
        "predicate": "attributed_to",
        "label": "is attributed to",
        "family": "provenance",
        "directed": True,
        "symmetric": False,
        "inverse": "attributed"
    },
    {
        "predicate": "associated_activity",
        "label": "is associated with activity",
        "family": "provenance",
        "directed": True,
        "symmetric": False,
        "inverse": "associated_activity"
    },
    {
        "predicate": "informed_by",
        "label": "was informed by",
        "family": "provenance",
        "directed": True,
        "symmetric": False,
        "inverse": "informs"
    },
    {
        "predicate": "invalidated_by",
        "label": "was invalidated by",
        "family": "provenance",
        "directed": True,
        "symmetric": False,
        "inverse": "invalidates"
    },
    {
        "predicate": "cites",
        "label": "cites",
        "family": "citation",
        "directed": True,
        "symmetric": False,
        "inverse": "cited_by"
    },
    {
        "predicate": "cited_by",
        "label": "is cited by",
        "family": "citation",
        "directed": True,
        "symmetric": False,
        "inverse": "cites"
    },
    {
        "predicate": "competes_in",
        "label": "competes in",
        "family": "sports",
        "directed": True,
        "symmetric": False,
        "inverse": "has_competitor"
    },
    {
        "predicate": "plays_for",
        "label": "plays for",
        "family": "sports",
        "directed": True,
        "symmetric": False,
        "inverse": "has_player"
    },
    {
        "predicate": "coached_by",
        "label": "is coached by",
        "family": "sports",
        "directed": True,
        "symmetric": False,
        "inverse": "coaches"
    },
    {
        "predicate": "participates_in",
        "label": "participates in",
        "family": "events",
        "directed": True,
        "symmetric": False,
        "inverse": "has_participant"
    },
    {
        "predicate": "organizes",
        "label": "organizes",
        "family": "events",
        "directed": True,
        "symmetric": False,
        "inverse": "organized_by"
    },
    {
        "predicate": "donates_to",
        "label": "donates to",
        "family": "philanthropy",
        "directed": True,
        "symmetric": False,
        "inverse": "receives_donation_from"
    },
    {
        "predicate": "receives_donation_from",
        "label": "receives donation from",
        "family": "philanthropy",
        "directed": True,
        "symmetric": False,
        "inverse": "donates_to"
    },
    {
        "predicate": "complains_against",
        "label": "files complaint against",
        "family": "dispute",
        "directed": True,
        "symmetric": False,
        "inverse": "complaint_filed_by"
    },
    {
        "predicate": "disputes",
        "label": "disputes",
        "family": "dispute",
        "directed": True,
        "symmetric": False,
        "inverse": "disputed_by"
    },
    {
        "predicate": "appeals_to",
        "label": "appeals to",
        "family": "legal",
        "directed": True,
        "symmetric": False,
        "inverse": "receives_appeal_from"
    },
    {
        "predicate": "adjudicates",
        "label": "adjudicates",
        "family": "legal",
        "directed": True,
        "symmetric": False,
        "inverse": "adjudicated_by"
    },
    {
        "predicate": "moderated_by",
        "label": "is moderated by",
        "family": "trust_safety",
        "directed": True,
        "symmetric": False,
        "inverse": "moderates"
    },
    {
        "predicate": "consented_to",
        "label": "has consented to",
        "family": "consent",
        "directed": True,
        "symmetric": False,
        "inverse": "consent_given_by"
    },
    {
        "predicate": "revoked_by",
        "label": "was revoked by",
        "family": "governance",
        "directed": True,
        "symmetric": False,
        "inverse": "revokes"
    },
    {
        "predicate": "supersedes",
        "label": "supersedes",
        "family": "lifecycle",
        "directed": True,
        "symmetric": False,
        "inverse": "superseded_by"
    },
    {
        "predicate": "replaces",
        "label": "replaces",
        "family": "lifecycle",
        "directed": True,
        "symmetric": False,
        "inverse": "replaced_by"
    }
]

class RelationshipModelManager:
    def catalog(self): return deepcopy(RELATIONSHIP_TYPES)
    def status(self): return {"success": True, "component": "relationship_model", "relationship_predicate_count": len(RELATIONSHIP_TYPES), "read_only": True}

def get_manager(): return RelationshipModelManager()
