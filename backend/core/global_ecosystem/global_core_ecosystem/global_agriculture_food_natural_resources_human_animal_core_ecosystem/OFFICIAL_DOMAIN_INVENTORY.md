# Official Agriculture, Food and Natural Resources Domain Inventory

This inventory supplements the CORE's stable internal domain IDs with source-backed classifications published by the Food and Agriculture Organization of the United Nations (FAO).

## Source classifications

These lists are intentionally kept separate. FAO's thematic areas describe areas of work; FAOSTAT's domains organize statistical datasets. They are not interchangeable and are not presented as one canonical FAO taxonomy.

### FAO thematic areas

The current FAO Main Topics page lists the following thematic areas of work (captured for this repository inventory):

- Agrifood Economics
- Agrifood Systems
- Agroecology
- Animal Genetics
- Animal Health
- Animal Production
- Antimicrobial Resistance
- Aquaculture
- Biodiversity
- Biotechnology
- Capacity Development
- Child Labour in Agriculture
- Climate Change
- Communication for Development
- Conservation Agriculture
- Dairy Production and Products
- Decent Rural Employment
- Desert Locust
- Development Law
- Digital Agriculture
- Domestic Animal Diversity
- Early Warning
- Emergencies and Resilience
- Energy
- Environmental and Social Safeguards
- Fall Armyworm
- Family Farming
- Farmer Field Schools
- Feed Safety
- Fisheries
- Food Labelling
- Food Loss and Food Waste
- Food Safety
- Forests
- Gender
- Genetic Resources
- Globally Important Agricultural Heritage Systems
- Governance of Tenure
- Green Cities Initiative
- Hunger and Food Insecurity
- Inclusivity in Agrifood Systems
- Indigenous Peoples
- Inland Fisheries
- Innovation at FAO
- Joint Work on Agriculture
- Land and Water
- Livestock and the Environment
- Livestock Systems
- Mechanization
- Migration
- Nutrition
- One Country One Priority Product
- One Health
- Pastoralist Knowledge Hub
- Pest and Pesticide Management
- Peste des petits ruminants
- Plant Production and Protection
- Policy Support and Governance Gateway
- Pollination
- Poultry Production and Products
- Prices
- Research and Extension
- Resilience
- Right to Food
- Rural Youth
- School Food
- Science, Technology and Innovation
- Seeds
- Small Island Developing States, Least Developed Countries and Landlocked Developing Countries
- Soils
- Social Protection
- Support to Investment
- Sustainable Development Goals
- Trade
- Transboundary Plant Pests and Diseases
- World Food Situation

### FAOSTAT data domains

The FAO family-farming data-sources reference describes these FAOSTAT data-domain groupings:

- Production
- Trade
- SUA/FBS
- Food Security
- Prices
- Investment
- Inputs
- Population
- Emissions
- Agri-environmental Indicators
- Forestry
- ASTI R&D Indicators
- Emergency Response

FAOSTAT's live portal may expose additional datasets, subdomains, updated labels and discontinued series. This inventory is a source snapshot, not a promise that every dataset is currently active.

## Relationship to the internal CORE taxonomy

The existing stable internal domain IDs in `domain_catalog.py` remain authoritative for this repository's internal contracts. The official source inventory is a cross-reference layer; it does not rename, delete, renumber or claim FAO ownership of those internal IDs.

## Official sources

- FAO Main Topics / Thematic Areas of Work: https://www.fao.org/themes/en
- FAOSTAT: https://www.fao.org/faostat/en/
- FAOSTAT domain reference: https://www.fao.org/family-farming/data-sources/en/

## Operational boundary

This is metadata and documentation only. It does not call FAO services, download datasets, validate current endpoint availability, establish licensing rights, or claim live provider connectivity.
