# Google PHP Ecosystem

Framework-neutral PHP adapter boundary for Google APIs and Cloud services.

- Uses official Google PHP client packages when installed by the host application.
- Does not install dependencies, read credentials, create clients, or make network calls.
- Reports Composer package availability separately from live API connectivity.

Requires PHP 8.1+. Composer dependencies remain the responsibility of the consuming application.
