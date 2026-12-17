"""Canonical vendor-neutral enterprise taxonomy."""
from copy import deepcopy
DOMAINS=tuple({"domain_id":x[0],"name":x[1],"description":x[2]} for x in [["msme","MSME","Micro, small and medium enterprise ecosystem."],["sme","SME","Small and medium-sized enterprise ecosystem."],["startups","Startups","Early-stage ventures and startup ecosystem."],["solo_preneur","Solo-preneur","Independent owner-operated entrepreneur."],["solo_preneurship","Solo-preneurship","Solo business models and independent work."],["business_men","Business Men","Men participating in business ownership and leadership."],["business_women","Business Women","Women participating in business ownership and leadership."],["women_preneur","Women-preneur","Women founders and independent business operators."],["women_preneurship","Women-preneurship","Women-led venture creation and growth."],["men_preneur","Men-preneur","Men founders and independent business operators."],["men_preneurship","Men-preneurship","Men-led venture creation and growth."],["entrepreneurs","Entrepreneurs","Founders, owners, operators and business builders."],["entrepreneurship","Entrepreneurship","Opportunity discovery, venture creation and value creation."],["entrepreneurial_research","Entrepreneurial Research","Market, customer, sector and feasibility research."],["business_research","Business Research","Applied enterprise research and decision support."],["innovation","Innovation","Product, service, process and business-model innovation."],["business_creation","Business Creation","Idea development, formation readiness and launch."],["business_development","Business Development","Partnerships, markets, revenue and capability building."],["business_growth","Business Growth","Customer, revenue, team and sustainable growth."],["business_management","Business Management","Strategy, governance, finance and operations."],["business_model_design","Business Model Design","Value propositions and revenue architecture."],["startup_validation","Startup Validation","Customer discovery and product-market evidence."],["incubation_acceleration","Incubation and Acceleration","Incubators, accelerators and venture studios."],["funding_investment_readiness","Funding and Investment Readiness","Bootstrapping, grants, debt and investor readiness."],["digital_entrepreneurship","Digital Entrepreneurship","Digital-first and online business ventures."],["ai_technology_entrepreneurship","AI and Technology Entrepreneurship","AI, software and deep-tech ventures."],["research_development_rd","Research and Development","Applied R&D, prototyping and commercialization."],["intellectual_property_commercialization","IP Commercialization","IP strategy, licensing and technology transfer."],["social_rural_entrepreneurship","Social and Rural Entrepreneurship","Inclusive, rural and impact-led ventures."],["family_business_succession","Family Business and Succession","Family enterprise governance and transition."],["international_entrepreneurship","International Entrepreneurship","Cross-border venture development and exports."]])
def list_domains(): return deepcopy(list(DOMAINS))
def get_domain(key):
 k=key.strip().casefold(); return next((deepcopy(x) for x in DOMAINS if x["domain_id"]==k),None)
def search_domains(q):
 k=q.strip().casefold(); return [deepcopy(x) for x in DOMAINS if k and k in " ".join(x.values()).casefold()]
def validate_domains():
 ids=[x["domain_id"] for x in DOMAINS]; return {"valid":len(ids)==len(set(ids)),"count":len(ids)}


# Expanded lifecycle, operating-model, sector and capability coverage
_EXTRA_DOMAIN_ROWS = [["business_ownership","Business Ownership","Ownership structures, control, accountability and transfer."],["business_legal_structures","Business Legal Structures","Sole proprietorships, partnerships, companies and cooperative structures."],["business_registration_compliance","Business Registration and Compliance","Registration pathways, statutory obligations and compliance readiness."],["business_governance","Business Governance","Decision rights, boards, controls, ethics and accountability."],["business_risk_management","Business Risk Management","Enterprise risk identification, mitigation, continuity and resilience."],["business_finance","Business Finance","Financial planning, capital allocation, cash flow and financial controls."],["accounting_bookkeeping","Accounting and Bookkeeping","Accounting systems, bookkeeping, reporting and recordkeeping."],["taxation_readiness","Taxation Readiness","Tax planning awareness, records and professional compliance readiness."],["cash_flow_working_capital","Cash Flow and Working Capital","Liquidity, receivables, payables and working-capital discipline."],["pricing_revenue_management","Pricing and Revenue Management","Pricing strategy, revenue streams and unit economics."],["business_procurement","Procurement and Vendor Management","Sourcing, purchasing, supplier selection and vendor governance."],["supply_chain_operations","Supply Chain and Operations","Production, fulfilment, inventory and operational performance."],["quality_productivity","Quality and Productivity","Quality systems, continuous improvement and productivity."],["human_resources_people","Human Resources and People","Workforce planning, hiring, people operations and retention."],["leadership_management","Leadership and Management","Leadership capability, management systems and team effectiveness."],["workplace_safety","Workplace Safety and Wellbeing","Workplace safety, occupational wellbeing and risk awareness."],["sales_business_development","Sales and Business Development","Sales processes, pipeline, partnerships and account development."],["marketing_brand_strategy","Marketing and Brand Strategy","Brand positioning, marketing strategy and communications."],["digital_marketing_commerce","Digital Marketing and Commerce","Digital acquisition, online selling and commerce operations."],["customer_experience_retention","Customer Experience and Retention","Customer service, experience design, loyalty and retention."],["ecommerce_marketplaces","E-commerce and Marketplaces","Online stores, marketplaces, digital products and platform selling."],["export_import_trade","Export, Import and Trade","Cross-border trade, market access and trade readiness."],["franchise_licensing","Franchise and Licensing Models","Franchise systems, licensing and replication models."],["cooperative_collective_enterprise","Cooperative and Collective Enterprise","Member-owned, cooperative and collective business structures."],["rural_agri_enterprise","Rural and Agribusiness Enterprise","Agriculture-linked, rural and local value-chain enterprises."],["manufacturing_industrial_enterprise","Manufacturing and Industrial Enterprise","Manufacturing, industrial production and supplier ecosystems."],["professional_services_enterprise","Professional Services Enterprise","Consulting, agencies, independent practices and expert services."],["creative_cultural_enterprise","Creative and Cultural Enterprise","Creative industries, arts, media and cultural businesses."],["healthcare_enterprise","Healthcare Enterprise","Healthcare delivery businesses and health innovation ventures."],["education_training_enterprise","Education and Training Enterprise","Education, learning, training and skill-development businesses."],["real_estate_construction_enterprise","Real Estate and Construction Enterprise","Property, construction, facilities and built-environment businesses."],["energy_environment_enterprise","Energy and Environment Enterprise","Energy, climate, circular economy and environmental ventures."],["transport_logistics_enterprise","Transport and Logistics Enterprise","Mobility, freight, warehousing and logistics ventures."],["hospitality_tourism_enterprise","Hospitality and Tourism Enterprise","Hospitality, travel, tourism and experience businesses."],["technology_software_enterprise","Technology and Software Enterprise","Software, SaaS, IT services and technology ventures."],["cybersecurity_data_enterprise","Cybersecurity and Data Enterprise","Cybersecurity, privacy, data services and trusted digital operations."],["product_service_design","Product and Service Design","Customer-centred product, service and experience design."],["product_lifecycle_management","Product Lifecycle Management","Product roadmaps, lifecycle, portfolio and release management."],["intellectual_property_strategy","Intellectual Property Strategy","IP identification, protection strategy and rights management."],["technology_transfer","Technology Transfer","Research transfer, licensing pathways and industry collaboration."],["sustainability_esg","Sustainability and ESG","Environmental, social and governance practices and reporting readiness."],["impact_measurement","Impact Measurement","Social, environmental and economic outcome measurement."],["business_continuity","Business Continuity and Resilience","Continuity planning, crisis response and operational resilience."],["mergers_acquisitions","Mergers and Acquisitions","Acquisition readiness, integration and transaction planning."],["business_valuation_exit","Business Valuation and Exit Planning","Valuation readiness, ownership transition and exit strategy."],["succession_nextgen","Succession and Next-generation Leadership","Leadership transition, family governance and continuity."],["international_market_entry","International Market Entry","Country selection, market entry and cross-border operating models."],["public_private_partnerships","Public-private Partnerships","Public procurement readiness and partnership models."],["nonprofit_social_enterprise","Nonprofit and Social Enterprise","Mission-led organizations, earned income and impact ventures."],["women_youth_inclusion","Women and Youth Enterprise Inclusion","Inclusive access, capability development and founder participation."],["business_education_capacity","Business Education and Capacity Building","Lifelong learning, founder capability and workforce upskilling."],["business_data_analytics","Business Data and Analytics","Business intelligence, measurement, forecasting and decision support."],["automation_process_digitalization","Automation and Process Digitalization","Workflow automation, process redesign and digital transformation."],["open_innovation_ecosystems","Open Innovation Ecosystems","Corporate-startup collaboration, open innovation and ecosystem building."],["venture_portfolio_management","Venture and Portfolio Management","Multi-venture oversight, portfolio strategy and venture governance."],["business_ethics_integrity","Business Ethics and Integrity","Ethical conduct, anti-corruption controls and responsible enterprise."],["business_security_privacy","Business Security and Privacy","Information security, privacy management and operational safeguards."],["business_dispute_resolution","Business Dispute Resolution","Negotiation, mediation readiness and commercial dispute management."],["business_partnership_alliances","Business Partnerships and Alliances","Strategic alliances, joint ventures and partner ecosystems."],["business_location_facilities","Business Location and Facilities","Site selection, facilities planning and workplace infrastructure."]]
DOMAINS = DOMAINS + tuple({"domain_id": x[0], "name": x[1], "description": x[2]} for x in _EXTRA_DOMAIN_ROWS)


# Geographic operating scopes: one canonical taxonomy, two jurisdictional views.
GEOGRAPHIC_SCOPES = ({"scope_id": "bharat", "scope_name": "Bharat", "description": "India-focused jurisdiction, market and operating context."}, {"scope_id": "global_world", "scope_name": "Global World", "description": "Cross-border and international market context."})
def list_scoped_domains():
    """Return Bharat and Global World views for every canonical domain."""
    return [dict(domain, scope_id=scope["scope_id"], scope_name=scope["scope_name"], scoped_domain_id=f'{scope["scope_id"]}_{domain["domain_id"]}', scoped_name=f'{scope["scope_name"]} {domain["name"]}') for domain in list_domains() for scope in GEOGRAPHIC_SCOPES]
def get_scoped_domain(key):
    normalized = key.strip().casefold()
    return next((item for item in list_scoped_domains() if item["scoped_domain_id"] == normalized), None)
def list_geographic_scopes():
    return [dict(scope) for scope in GEOGRAPHIC_SCOPES]


# Hierarchical geographic coverage. Administrative records below state level are
# loaded from authoritative country gazetteers; this seed never claims completeness.
GEOGRAPHY_LEVELS = ("world", "country", "state_province_territory", "district_county",
                    "subdistrict_tehsil_taluka", "city_town_municipality",
                    "village_panchayat_locality")
INDIA_STATES_AND_UTS = (
    "Andhra Pradesh", "Arunachal Pradesh", "Assam", "Bihar", "Chhattisgarh",
    "Goa", "Gujarat", "Haryana", "Himachal Pradesh", "Jharkhand", "Karnataka",
    "Kerala", "Madhya Pradesh", "Maharashtra", "Manipur", "Meghalaya",
    "Mizoram", "Nagaland", "Odisha", "Punjab", "Rajasthan", "Sikkim",
    "Tamil Nadu", "Telangana", "Tripura", "Uttar Pradesh", "Uttarakhand",
    "West Bengal", "Andaman and Nicobar Islands", "Chandigarh",
    "Dadra and Nagar Haveli and Daman and Diu", "Delhi", "Jammu and Kashmir",
    "Ladakh", "Lakshadweep", "Puducherry",
)
class GeographicRegistry:
    """Validated parent-child location registry for Bharat and all world markets."""
    def __init__(self, records=()):
        self._rows = {
            "bharat": {"location_id":"bharat","name":"Bharat","level":"world","parent_id":None,"scope_id":"bharat"},
            "global_world": {"location_id":"global_world","name":"Global World","level":"world","parent_id":None,"scope_id":"global_world"},
            "india": {"location_id":"india","name":"India","level":"country","parent_id":"bharat","scope_id":"bharat","country_code":"IN"},
        }
        for name in INDIA_STATES_AND_UTS:
            slug=name.casefold().replace(" ","-").replace("&","and")
            self._rows["in-"+slug]={"location_id":"in-"+slug,"name":name,"level":"state_province_territory","parent_id":"india","scope_id":"bharat","country_code":"IN"}
        if records: self.import_records(records)
    def add(self, row):
        item = dict(row)
        key = item.get("location_id")
        parent = self._rows.get(item.get("parent_id"))
        level = item.get("level")
        if not key or key in self._rows:
            raise ValueError("LOCATION_ID_MISSING_OR_DUPLICATE")
        if not parent:
            raise ValueError("LOCATION_PARENT_NOT_FOUND")
        if level not in GEOGRAPHY_LEVELS[1:]:
            raise ValueError("INVALID_LOCATION_LEVEL")
        allowed_parents = {
            "country": {"world"},
            "state_province_territory": {"country"},
            "district_county": {"state_province_territory"},
            "subdistrict_tehsil_taluka": {"district_county"},
            "city_town_municipality": {"district_county", "subdistrict_tehsil_taluka"},
            "village_panchayat_locality": {"district_county", "subdistrict_tehsil_taluka", "city_town_municipality"},
        }
        if parent.get("level") not in allowed_parents[level]:
            raise ValueError("INVALID_GEOGRAPHIC_PARENT_LEVEL")
        if item.get("scope_id") != parent["scope_id"]:
            raise ValueError("LOCATION_SCOPE_MISMATCH")
        if not item.get("name"):
            raise ValueError("LOCATION_NAME_REQUIRED")
        self._rows[key] = item
        return deepcopy(item)
    def import_records(self, records):
        pending = {}
        for record in records:
            row = dict(record)
            key = row.get("location_id")
            if not key:
                raise ValueError("LOCATION_ID_REQUIRED")
            if key in pending or key in self._rows:
                raise ValueError("LOCATION_ID_MISSING_OR_DUPLICATE")
            pending[key] = row
        count = len(pending)
        while pending:
            ready=[(k,v) for k,v in pending.items() if v.get("parent_id") in self._rows]
            if not ready: raise ValueError("LOCATION_PARENT_MISSING_OR_CYCLIC")
            for key,row in ready:
                self.add(row); del pending[key]
        return {"imported_count":count,"total_count":len(self._rows)}
    def get(self, location_id):
        row=self._rows.get(location_id); return deepcopy(row) if row else None
    def children(self, parent_id):
        return [deepcopy(x) for x in self._rows.values() if x.get("parent_id")==parent_id]
    def by_scope(self, scope_id):
        return [deepcopy(x) for x in self._rows.values() if x.get("scope_id")==scope_id]
    def validate(self):
        errors=[]
        for key,row in self._rows.items():
            parent=row.get("parent_id")
            if parent is not None and parent not in self._rows: errors.append(key+": missing parent")
            elif parent is not None and self._rows[parent]["scope_id"]!=row["scope_id"]: errors.append(key+": scope mismatch")
        return {"valid":not errors,"location_count":len(self._rows),"errors":errors}

    def enterprise_coverage(self, location_id):
        """Expose the full domain and service taxonomy at a selected place."""
        location=self.get(location_id)
        if not location:
            raise KeyError("LOCATION_NOT_FOUND")
        from ..global_bada_business_core_ecosystem.global_msme_sme_startup_solo_preneur_solo_preneurship_business_men_business_women_women_preneur_women_preneurship_men_preneur_men_preneurship_entrepreneur_entrepreneurship_research_innovation_import_export_service_work_business_core_ecosystem.manager import get_manager as get_business_manager
        return {
            "location": location,
            "domains": list_domains(),
            "services_work_business": get_business_manager().list_services(),
            "coverage_mode": "ALL_CANONICAL_DOMAINS_AND_SERVICE_CLASSIFICATIONS",
        }
    def coverage(self):
        counts={level:0 for level in GEOGRAPHY_LEVELS}
        for row in self._rows.values(): counts[row["level"]]+=1
        return {"by_level":counts,"location_count":len(self._rows),
                "state_union_territory_seed_count":len(INDIA_STATES_AND_UTS),
                "district_city_village_and_world_country_data":"REQUIRES_AUTHORITATIVE_GAZETTEER_IMPORT"}
def get_geographic_registry(records=()):
    return GeographicRegistry(records)
