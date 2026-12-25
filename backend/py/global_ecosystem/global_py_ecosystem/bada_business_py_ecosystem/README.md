# BADA BUSINESS PYTHON ECOSYSTEM

Python-side, read-only adapter for Bada Business catalog resources.

Location:

`backend/py/global_ecosystem/global_py_ecosystem/bada_business_py_ecosystem/`

## Usage

```python
from bada_business_py_ecosystem import BadaBusinessPYAdapter

adapter = BadaBusinessPYAdapter(catalog_links)
catalog = adapter.catalog()
matches = adapter.search("digital")
```

Pass catalog records from the canonical backend catalog. This adapter does not
duplicate referral URLs, authenticate with Bada Business, or perform account,
payment, enrollment, lead, or transaction operations. It does not claim a live
provider connection; `connected` remains `False`.
