# Google reCAPTCHA Enterprise API — ENGINE ecosystem

Official technical reference: https://docs.cloud.google.com/recaptcha/docs/reference/rest

## Resource-level references

- [reCAPTCHA Enterprise Assessments REST resource](https://docs.cloud.google.com/recaptcha/docs/reference/rest/v1/projects.assessments) — Creates and annotates risk assessments for events; assessment responses include token properties and risk analysis.
- [reCAPTCHA Enterprise FirewallPolicies REST resource](https://docs.cloud.google.com/recaptcha/docs/reference/rest/v1/projects.firewallpolicies) — Creates, deletes, gets, lists, patches and reorders project firewall policies.
- [reCAPTCHA Enterprise RelatedAccountGroups REST resource](https://docs.cloud.google.com/recaptcha/docs/reference/rest/v1/projects.relatedaccountgroups) — Lists groups of related accounts; Google documents this Related Accounts feature as Enterprise-subscription and Pre-GA limited.
- [reCAPTCHA Enterprise RelatedAccountGroupMemberships REST resource](https://docs.cloud.google.com/recaptcha/docs/reference/rest/v1/projects.relatedaccountgroups.memberships) — Lists memberships within a related-account group; access is subject to Related Accounts feature availability.

The API exposes key management, risk assessments, firewall policies and related-account resources. Related Accounts is a Pre-GA feature requiring an Enterprise subscription; its availability and terms are limited. Legacy v1beta1 assessment methods should not be treated as the preferred current interface where v1 is available.

No product-specific ENGINE runtime adapter, authorization setup, live API connection, or production execution is verified.
