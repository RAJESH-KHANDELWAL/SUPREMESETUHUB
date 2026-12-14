# Google Config Ecosystem

The Google Config Ecosystem is the Google-provider configuration namespace under
the Global Config Ecosystem.

## Scope

- Safe, disabled-by-default integration settings.
- Google Cloud project, region, and default resource location.
- Runtime credential reference through `GOOGLE_CREDENTIALS_PATH`; do not commit
  credential files, private keys, API keys, or service-account JSON.
- Environment, request timeout, and bounded retry configuration.
- Validation and secret-redacted snapshots/diagnostics.

## Environment variables

| Variable | Default | Purpose |
| --- | --- | --- |
| `GOOGLE_ENABLED` | `false` | Explicitly enable the integration |
| `GOOGLE_ENVIRONMENT` | `development` | Runtime environment |
| `GOOGLE_PROJECT_ID` | empty | Google Cloud project ID |
| `GOOGLE_REGION` | `asia-south1` | Default region |
| `GOOGLE_DEFAULT_LOCATION` | `asia-south1` | Default resource location |
| `GOOGLE_CREDENTIALS_PATH` | empty | Runtime path to credentials |
| `GOOGLE_REQUEST_TIMEOUT_SECONDS` | `30` | Request timeout (1–300) |
| `GOOGLE_MAX_RETRIES` | `3` | Retry count (0–10) |

Use workload identity or a securely mounted credentials file in deployed
environments. Never place credential contents in source control.
