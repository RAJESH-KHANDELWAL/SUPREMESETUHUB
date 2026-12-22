Repository-level workflow resources and workflow organization.

Canonical backend Infrastructure workflow definitions use full domain names and live under `backend/workflow/`. Legacy repository-level aliases using shortened domain names (CDN, DNS, FTP, IPAM, SSL and OS) were retired after checking that their full-name counterparts exist:

- `workflow_backend_global_content_delivery_network_ecosystem.yml`
- `workflow_backend_global_domain_name_system_ecosystem.yml`
- `workflow_backend_global_file_transfer_protocol_ecosystem.yml`
- `workflow_backend_global_ip_address_management_ecosystem.yml`
- `workflow_backend_global_transport_layer_security_ecosystem.yml`
- `workflow_backend_global_infrastructure_operating_system_ecosystem.yml`

GitHub Actions execution is orchestrated from the repository-root `.github/workflows/` directory. Backend and Frontend layer-local workflow resources remain under their respective layer directories.
