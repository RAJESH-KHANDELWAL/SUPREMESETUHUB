"""Entity model metadata manager for CORE."""
from copy import deepcopy

ENTITY_TYPES = [
    {
        "entity_type": "person",
        "label": "Person / individual",
        "family": "human",
        "definition": "Natural person, living or deceased"
    },
    {
        "entity_type": "organization",
        "label": "Organization",
        "family": "organization",
        "definition": "Formal or informal organized body"
    },
    {
        "entity_type": "legal_entity",
        "label": "Legal entity",
        "family": "organization",
        "definition": "Entity recognized by law"
    },
    {
        "entity_type": "company",
        "label": "Company",
        "family": "organization",
        "definition": "Incorporated or registered business"
    },
    {
        "entity_type": "government_body",
        "label": "Government body",
        "family": "public",
        "definition": "State, ministry, department or agency"
    },
    {
        "entity_type": "jurisdiction",
        "label": "Jurisdiction",
        "family": "place",
        "definition": "Territory with legal authority"
    },
    {
        "entity_type": "court",
        "label": "Court or tribunal",
        "family": "legal",
        "definition": "Judicial or quasi-judicial body"
    },
    {
        "entity_type": "association",
        "label": "Association",
        "family": "organization",
        "definition": "Membership-based body"
    },
    {
        "entity_type": "nonprofit",
        "label": "Nonprofit organization",
        "family": "organization",
        "definition": "Nonprofit or charitable body"
    },
    {
        "entity_type": "educational_institution",
        "label": "Educational institution",
        "family": "organization",
        "definition": "School, college, university or training body"
    },
    {
        "entity_type": "healthcare_provider",
        "label": "Healthcare provider",
        "family": "organization",
        "definition": "Provider organization or practitioner"
    },
    {
        "entity_type": "financial_institution",
        "label": "Financial institution",
        "family": "organization",
        "definition": "Bank, lender, fund or payment institution"
    },
    {
        "entity_type": "insurer",
        "label": "Insurer",
        "family": "organization",
        "definition": "Insurance provider"
    },
    {
        "entity_type": "employer",
        "label": "Employer",
        "family": "organization",
        "definition": "Entity employing workers"
    },
    {
        "entity_type": "employee",
        "label": "Employee / worker",
        "family": "person",
        "definition": "Person providing work under an arrangement"
    },
    {
        "entity_type": "shareholder",
        "label": "Shareholder",
        "family": "person_or_organization",
        "definition": "Holder of equity or shares"
    },
    {
        "entity_type": "beneficial_owner",
        "label": "Beneficial owner",
        "family": "person_or_organization",
        "definition": "Natural person or entity with ultimate benefit/control"
    },
    {
        "entity_type": "director",
        "label": "Director",
        "family": "person",
        "definition": "Person holding a board/director role"
    },
    {
        "entity_type": "officer",
        "label": "Officer",
        "family": "person",
        "definition": "Person holding an officer role"
    },
    {
        "entity_type": "founder",
        "label": "Founder",
        "family": "person_or_organization",
        "definition": "Originator/founder of an entity"
    },
    {
        "entity_type": "partner",
        "label": "Partner",
        "family": "person_or_organization",
        "definition": "Partner in a legal or commercial arrangement"
    },
    {
        "entity_type": "supplier",
        "label": "Supplier",
        "family": "organization_or_person",
        "definition": "Provider of goods/services"
    },
    {
        "entity_type": "customer",
        "label": "Customer",
        "family": "person_or_organization",
        "definition": "Buyer or recipient"
    },
    {
        "entity_type": "vendor",
        "label": "Vendor",
        "family": "person_or_organization",
        "definition": "Seller/provider"
    },
    {
        "entity_type": "contract",
        "label": "Contract",
        "family": "legal_instrument",
        "definition": "Agreement creating obligations"
    },
    {
        "entity_type": "license",
        "label": "License",
        "family": "legal_instrument",
        "definition": "Permission/right grant"
    },
    {
        "entity_type": "permit",
        "label": "Permit",
        "family": "legal_instrument",
        "definition": "Regulatory authorization"
    },
    {
        "entity_type": "regulation",
        "label": "Regulation",
        "family": "legal_instrument",
        "definition": "Binding rule or regulation"
    },
    {
        "entity_type": "case",
        "label": "Legal case",
        "family": "legal_proceeding",
        "definition": "Proceeding before court/tribunal"
    },
    {
        "entity_type": "claim",
        "label": "Claim",
        "family": "legal_or_financial",
        "definition": "Assertion of right, debt or entitlement"
    },
    {
        "entity_type": "asset",
        "label": "Asset",
        "family": "asset",
        "definition": "Tangible or intangible resource"
    },
    {
        "entity_type": "property",
        "label": "Property",
        "family": "asset",
        "definition": "Real or personal property"
    },
    {
        "entity_type": "real_estate",
        "label": "Real estate",
        "family": "asset",
        "definition": "Land/building interest"
    },
    {
        "entity_type": "intellectual_property",
        "label": "Intellectual property",
        "family": "asset",
        "definition": "Patent, trademark, copyright or related right"
    },
    {
        "entity_type": "account",
        "label": "Account",
        "family": "financial",
        "definition": "Financial or service account"
    },
    {
        "entity_type": "payment",
        "label": "Payment",
        "family": "transaction",
        "definition": "Transfer/settlement of value"
    },
    {
        "entity_type": "loan",
        "label": "Loan",
        "family": "financial",
        "definition": "Credit arrangement"
    },
    {
        "entity_type": "insurance_policy",
        "label": "Insurance policy",
        "family": "financial",
        "definition": "Contract of insurance"
    },
    {
        "entity_type": "fund",
        "label": "Fund",
        "family": "financial",
        "definition": "Investment or pooled fund"
    },
    {
        "entity_type": "security",
        "label": "Financial security",
        "family": "financial_asset",
        "definition": "Equity/debt instrument"
    },
    {
        "entity_type": "product",
        "label": "Product",
        "family": "commercial",
        "definition": "Good or digital product"
    },
    {
        "entity_type": "service",
        "label": "Service",
        "family": "commercial",
        "definition": "Service offering"
    },
    {
        "entity_type": "order",
        "label": "Order",
        "family": "transaction",
        "definition": "Commercial purchase/order record"
    },
    {
        "entity_type": "shipment",
        "label": "Shipment",
        "family": "logistics",
        "definition": "Consignment or shipment"
    },
    {
        "entity_type": "facility",
        "label": "Facility",
        "family": "place_or_asset",
        "definition": "Operational site or facility"
    },
    {
        "entity_type": "vehicle",
        "label": "Vehicle",
        "family": "asset",
        "definition": "Transport vehicle"
    },
    {
        "entity_type": "device",
        "label": "Device",
        "family": "technology",
        "definition": "Physical or virtual device"
    },
    {
        "entity_type": "software",
        "label": "Software",
        "family": "digital",
        "definition": "Software system or application"
    },
    {
        "entity_type": "dataset",
        "label": "Dataset",
        "family": "digital",
        "definition": "Structured data collection"
    },
    {
        "entity_type": "document",
        "label": "Document",
        "family": "information",
        "definition": "Record or information object"
    },
    {
        "entity_type": "credential",
        "label": "Credential",
        "family": "identity",
        "definition": "Identity or qualification credential"
    },
    {
        "entity_type": "identifier",
        "label": "Identifier",
        "family": "identity",
        "definition": "Assigned identity/reference code"
    },
    {
        "entity_type": "event",
        "label": "Event",
        "family": "activity",
        "definition": "Occurrence with time/place/participants"
    },
    {
        "entity_type": "activity",
        "label": "Activity",
        "family": "activity",
        "definition": "Action/process performed by agents"
    },
    {
        "entity_type": "project",
        "label": "Project",
        "family": "activity",
        "definition": "Coordinated work with objectives"
    },
    {
        "entity_type": "role",
        "label": "Role",
        "family": "role",
        "definition": "Capacity in which an agent participates"
    },
    {
        "entity_type": "position",
        "label": "Position",
        "family": "role",
        "definition": "Employment/office position"
    },
    {
        "entity_type": "membership",
        "label": "Membership",
        "family": "relationship_record",
        "definition": "Membership record or status"
    },
    {
        "entity_type": "relationship_record",
        "label": "Relationship record",
        "family": "relationship_record",
        "definition": "Qualified assertion connecting entities"
    },
    {
        "entity_type": "evidence",
        "label": "Evidence",
        "family": "provenance",
        "definition": "Evidence supporting an assertion"
    },
    {
        "entity_type": "source",
        "label": "Source",
        "family": "provenance",
        "definition": "Origin of a claim or record"
    },
    {
        "entity_type": "place",
        "label": "Place",
        "family": "geospatial",
        "definition": "Geographic location or feature"
    },
    {
        "entity_type": "address",
        "label": "Address",
        "family": "geospatial",
        "definition": "Postal or physical address"
    },
    {
        "entity_type": "country",
        "label": "Country",
        "family": "geopolitical",
        "definition": "Sovereign state or country"
    },
    {
        "entity_type": "region",
        "label": "Region",
        "family": "geopolitical",
        "definition": "Administrative or geographic region"
    },
    {
        "entity_type": "community",
        "label": "Community",
        "family": "social",
        "definition": "Social or interest community"
    },
    {
        "entity_type": "family",
        "label": "Family / household",
        "family": "social",
        "definition": "Family or household grouping"
    },
    {
        "entity_type": "media_work",
        "label": "Media work",
        "family": "creative",
        "definition": "Creative work or publication"
    },
    {
        "entity_type": "creator",
        "label": "Creator",
        "family": "person_or_organization",
        "definition": "Author, artist or content creator"
    },
    {
        "entity_type": "platform",
        "label": "Platform",
        "family": "digital",
        "definition": "Digital platform or intermediary"
    },
    {
        "entity_type": "api",
        "label": "API",
        "family": "technology",
        "definition": "Application programming interface"
    },
    {
        "entity_type": "ai_model",
        "label": "AI model",
        "family": "technology",
        "definition": "Machine learning model"
    },
    {
        "entity_type": "agent",
        "label": "Agent",
        "family": "agent",
        "definition": "Person, organization or software acting in a capacity"
    },
    {
        "entity_type": "robot",
        "label": "Robot",
        "family": "technology",
        "definition": "Robotic system"
    },
    {
        "entity_type": "species",
        "label": "Species",
        "family": "biological",
        "definition": "Biological taxon"
    },
    {
        "entity_type": "ecosystem",
        "label": "Ecosystem",
        "family": "environmental",
        "definition": "Ecological system"
    },
    {
        "entity_type": "standard",
        "label": "Standard",
        "family": "governance",
        "definition": "Technical or normative standard"
    },
    {
        "entity_type": "certification",
        "label": "Certification",
        "family": "governance",
        "definition": "Conformity or competence certification"
    },
    {
        "entity_type": "regulator",
        "label": "Regulator",
        "family": "public",
        "definition": "Authority supervising regulated activity"
    },
    {
        "entity_type": "professional_body",
        "label": "Professional body",
        "family": "organization",
        "definition": "Professional association or regulator"
    },
    {
        "entity_type": "sports_team",
        "label": "Sports team",
        "family": "organization",
        "definition": "Competitive sports team"
    },
    {
        "entity_type": "sports_league",
        "label": "Sports league",
        "family": "organization",
        "definition": "Competition organizer"
    },
    {
        "entity_type": "venue",
        "label": "Venue",
        "family": "place",
        "definition": "Location hosting events or activities"
    },
    {
        "entity_type": "charity",
        "label": "Charity",
        "family": "organization",
        "definition": "Charitable entity"
    },
    {
        "entity_type": "grant",
        "label": "Grant",
        "family": "financial",
        "definition": "Awarded funding"
    },
    {
        "entity_type": "donation",
        "label": "Donation",
        "family": "transaction",
        "definition": "Gift or contribution"
    },
    {
        "entity_type": "subscription",
        "label": "Subscription",
        "family": "commercial",
        "definition": "Recurring access or service relationship"
    },
    {
        "entity_type": "reservation",
        "label": "Reservation",
        "family": "transaction",
        "definition": "Booking for service, venue or travel"
    },
    {
        "entity_type": "travel_booking",
        "label": "Travel booking",
        "family": "transaction",
        "definition": "Travel-related booking"
    }
]

class EntityModelManager:
    def catalog(self): return deepcopy(ENTITY_TYPES)
    def status(self): return {"success": True, "component": "entity_model", "entity_type_count": len(ENTITY_TYPES), "read_only": True}

def get_manager(): return EntityModelManager()
