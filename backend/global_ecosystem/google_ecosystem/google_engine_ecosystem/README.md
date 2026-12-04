# Google ENGINE Ecosystem

## Responsibility
ENGINE describes publicly documented execution and processing capabilities offered by Google products: virtual machines, container orchestration, serverless execution, managed data processing, workflow execution, model inference/training and other documented compute runtimes.

ENGINE is a **repository-defined technical view**. Google does not publish a universal product catalogue under this exact ENGINE taxonomy.

## Owns
- Documented execution/runtime capability records
- Workload types, supported runtimes and deployment modes
- Processing/compute constraints and supported regions where documented
- Runtime lifecycle, scaling, scheduling and orchestration metadata
- Product-to-capability mappings with direct official evidence
- Execution policy and capability contracts (not actual workload execution)

## Does not own
Product identity (CORE), public endpoint contracts (API), persistent data semantics (DATABASE/STORAGE), server infrastructure/hosting operations (SERVER), or the authoritative Cloud product list (CLOUD).

## Folder and file contract
Product namespaces use `google_<product_slug>_engine_ecosystem/` only where official documentation demonstrates an execution/processing capability. Root architecture includes `engine.py`, `models.py`, `registry.py`, `runtime.py`, `dispatch/`, `planning/`, `services/`, `official_catalog/`, `google_official_data/`, `manager.py`, `manager.php` and tests.

The provider-level ENGINE manager is read-only and reports repository inventory/source coverage; it does not launch jobs or connect to Google.

## Evidence examples
Compute Engine (VM execution), Google Kubernetes Engine (managed Kubernetes), Cloud Run (serverless containers), and Dataflow (managed data processing) are examples of documented capability families. These mappings must remain product-specific and sourced.

Never infer Google's private internal engines, proprietary scheduler topology or undisclosed runtime components. A folder count is not a Google-published engine count.
