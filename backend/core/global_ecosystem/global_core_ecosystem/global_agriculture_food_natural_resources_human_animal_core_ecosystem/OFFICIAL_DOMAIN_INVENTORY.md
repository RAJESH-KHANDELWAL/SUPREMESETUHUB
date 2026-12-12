# Official Agriculture, Food, Natural Resources and Human/Animal Inventory

**Scope:** source-linked global reference register; not an exhaustive or FAO-endorsed universal taxonomy.

## Stable repository domains and authoritative crosswalk

| Stable CORE domain ID | Canonical domain name | Scope | Example official sources |
|---|---|---|---|
| agriculture_and_farming | Agriculture and Farming | Crops, seeds, horticulture, farm systems and production | FAO, CGIAR, IRRI, CIMMYT |
| food_systems | Food Systems | Food security, nutrition, safety, processing and value chains | FAO, WHO, WFP, Codex |
| natural_resources | Natural Resources | Land, soil, forests, biodiversity and ecosystems | FAO, UNEP, CBD, GBIF |
| water_and_irrigation | Water and Irrigation | Water resources, irrigation, hydrology and watersheds | FAO AQUASTAT, UN-Water, WMO, USGS |
| human_and_communities | Human and Communities | Rural livelihoods, employment, inclusion and community outcomes | IFAD, ILO, WFP, WHO, UNICEF |
| animal_and_livestock | Animal and Livestock | Livestock production, animal health, welfare and One Health | FAO, WOAH, WHO |
| fisheries_and_aquaculture | Fisheries and Aquaculture | Marine/inland fisheries and aquaculture | FAO, WOAH, NOAA |
| climate_and_environment | Climate and Environment | Climate, adaptation, emissions, weather and safeguards | WMO, UNFCCC, UNEP, NASA, Copernicus |
| research_and_knowledge | Research and Knowledge | Agricultural science, extension and knowledge systems | CGIAR, FAO, IRRI, CIMMYT |
| technology_and_innovation | Technology and Innovation | Digital agriculture, biotechnology and remote sensing | FAO, NASA, Copernicus, CGIAR |
| trade_and_market_access | Trade and Market Access | Agricultural trade, commodities and market access | WTO, UNCTAD, ITC, OECD, World Bank |
| governance_and_standards | Governance and Standards | Policy, food/plant/animal standards and governance | Codex, IPPC, WOAH, WTO |

## FAO source classifications
FAO publishes thematic areas of work at https://www.fao.org/themes/en. The machine-readable source snapshot is in official_domain_catalog.py. These are source classifications, not repository domain IDs and not an assertion that FAO endorses this internal taxonomy.

## FAOSTAT statistical domains
The FAO data-source reference (https://www.fao.org/family-farming/data-sources/en/) lists statistical groupings separately from thematic areas: Production; Trade; SUA/FBS; Food Security; Prices; Investment; Inputs; Population; Emissions; Agri-environmental Indicators; Forestry; ASTI R&D Indicators; Emergency Response.

FAOSTAT portal: https://www.fao.org/faostat/en/. Dataset availability and labels can change.

## Official institutions and programmes
The structured register maps 25 organizations/programmes to stable CORE IDs: FAO, WHO, WFP, IFAD, ILO, WOAH, IPPC, Codex Alimentarius Commission, UNEP, WMO, UNFCCC, UN-Water, CGIAR, World Bank, WTO, UNCTAD, OECD, GBIF, NOAA, NASA, Copernicus, IRRI, CIMMYT, UNICEF and ITC. Mappings show relevance, not legal ownership or regulatory jurisdiction.

## International standards and frameworks
- Codex Alimentarius standards — https://www.fao.org/fao-who-codexalimentarius/codex-texts/en/
- International Standards for Phytosanitary Measures (ISPMs) — https://www.ippc.int/en/core-activities/standards-setting/ispms/
- WOAH international standards — https://www.woah.org/en/what-we-do/standards/
- WTO SPS Agreement — https://www.wto.org/english/tratop_e/sps_e/spsagr_e.htm
- WTO TBT Agreement — https://www.wto.org/english/tratop_e/tbt_e/tbt_e.htm
- Kunming-Montreal Global Biodiversity Framework — https://www.cbd.int/gbf
- Paris Agreement — https://unfccc.int/process-and-meetings/the-paris-agreement

## Governance
Internal domain IDs are stable repository-owned identifiers. FAO themes, FAOSTAT groupings, institutions and standards remain separate registers. Add national regulators with explicit jurisdiction. API endpoints and authentication belong in the API ecosystem.

**Operational boundary:** metadata crosswalk only; no live requests, licensing approval, regulatory certification or provider connectivity is implied.


## Domain package and subdomain register

Each canonical domain has a dedicated package with machine-readable subdomain catalogue and Python/PHP managers. Subdomain labels are repository-owned classifications, not an assertion that one institution publishes a universal taxonomy.

### Agriculture and Farming (`agriculture_and_farming`)

Crops, seeds, soil preparation, horticulture, protected cultivation, agroforestry, farm operations and primary production.

- Crop production and agronomy
- Seeds and planting material
- Soil health and fertility
- Horticulture and protected cultivation
- Farm management and mechanisation
- Agroforestry and regenerative agriculture
- Plant health and integrated pest management

**Source crosswalk:** FAO, CGIAR, CIMMYT, IRRI, USDA NASS

### Food Systems (`food_systems`)

Food security, nutrition, food safety, processing, storage, distribution, consumption and food-system resilience.

- Food security and availability
- Nutrition and dietary quality
- Food safety and contaminants
- Food processing and manufacturing
- Food storage and cold chains
- Food loss and waste
- Food retail and distribution

**Source crosswalk:** FAO, WHO, WFP, Codex Alimentarius Commission, USDA FoodData Central

### Natural Resources (`natural_resources`)

Land, soils, forests, biodiversity, ecosystems, minerals and sustainable resource stewardship.

- Land use and land cover
- Soils and soil carbon
- Forests and forest resources
- Biodiversity and genetic resources
- Ecosystem services and restoration
- Mineral and extractive resources
- Protected areas and conservation

**Source crosswalk:** FAO, UNEP, CBD, GBIF, Copernicus

### Water and Irrigation (`water_and_irrigation`)

Freshwater systems, irrigation, hydrology, groundwater, watersheds, water quality and water-use efficiency.

- Irrigation systems and scheduling
- Surface water and river basins
- Groundwater and aquifers
- Water quality and pollution
- Watershed and catchment management
- Agricultural water productivity
- Drainage and salinity

**Source crosswalk:** FAO AQUASTAT, UN-Water, USGS, WMO, FAO WaPOR

### Human and Communities (`human_and_communities`)

Rural livelihoods, labour, communities, inclusion, rights, skills, health and social development.

- Rural livelihoods and income
- Agricultural labour and decent work
- Women and youth in agriculture
- Indigenous and local communities
- Land tenure and rural rights
- Rural health, education and sanitation
- Migration and social protection

**Source crosswalk:** IFAD, ILO, UNICEF, WHO, World Bank

### Animal and Livestock (`animal_and_livestock`)

Livestock production, animal health, welfare, genetics, feed, veterinary systems and One Health.

- Livestock production systems
- Animal health and disease surveillance
- Veterinary services and medicines
- Animal welfare and husbandry
- Feed, fodder and nutrition
- Animal genetics and breeding
- Antimicrobial resistance and One Health

**Source crosswalk:** FAO, WOAH, WHO, USDA APHIS, CGIAR

### Fisheries and Aquaculture (`fisheries_and_aquaculture`)

Marine and inland fisheries, aquaculture, aquatic genetic resources and sustainable aquatic ecosystems.

- Marine capture fisheries
- Inland capture fisheries
- Aquaculture production systems
- Aquatic animal health and biosecurity
- Fisheries management and stock assessment
- Aquatic habitats and ecosystems
- Seafood value chains and traceability

**Source crosswalk:** FAO, WOAH, NOAA, CGIAR, CBD

### Climate and Environment (`climate_and_environment`)

Climate observations, adaptation, mitigation, emissions, hazards, environmental monitoring and resilience.

- Weather and climate observations
- Climate adaptation and resilience
- Agrifood greenhouse-gas emissions
- Disaster risk and early warning
- Environmental impact and safeguards
- Drought, flood and heat stress
- Carbon, land and ecosystem accounting

**Source crosswalk:** WMO, UNFCCC, UNEP, NASA, NOAA, Copernicus

### Research and Knowledge (`research_and_knowledge`)

Agricultural research, extension, education, evidence, knowledge systems and scientific collaboration.

- Agricultural research and development
- Research institutions and networks
- Extension and advisory services
- Open scientific literature and repositories
- Field trials and experimental evidence
- Education, training and capacity building
- Indigenous and local knowledge

**Source crosswalk:** CGIAR, FAO AGRIS, CIMMYT, IRRI, World Bank

### Technology and Innovation (`technology_and_innovation`)

Digital agriculture, machinery, sensors, AI, biotechnology, remote sensing and precision-farming systems.

- Precision agriculture and remote sensing
- Agricultural machinery and robotics
- IoT sensors and telemetry
- AI, analytics and decision support
- Biotechnology and bioinformatics
- Digital platforms and interoperability
- Traceability and digital identity

**Source crosswalk:** FAO, NASA, Copernicus, CGIAR, USDA

### Trade and Market Access (`trade_and_market_access`)

Agricultural commodities, domestic and international markets, trade policy, logistics, standards and market access.

- Commodity markets and prices
- Domestic agricultural marketing
- International trade and customs
- Trade policy and market access
- Supply chains and logistics
- Quality grading and certification
- Tariffs, SPS and trade facilitation

**Source crosswalk:** WTO, UN Comtrade, UNCTAD, ITC, OECD, World Bank

### Governance and Standards (`governance_and_standards`)

Public policy, regulatory institutions, food/plant/animal standards, compliance, ethics and accountability.

- Agricultural policy and institutions
- Food standards and Codex
- Plant health and phytosanitary standards
- Animal health and WOAH standards
- Trade SPS and TBT frameworks
- Land, water and environmental governance
- Compliance, ethics and safeguards

**Source crosswalk:** FAO, Codex, IPPC, WOAH, WTO, CBD, UNFCCC
