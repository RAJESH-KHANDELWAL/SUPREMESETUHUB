<?php
declare(strict_types=1);

/** Offline-first Google Cloud monitoring capability and readiness contract. */
final class GoogleMonitoringEcosystem
{
    public const NAME = 'GOOGLE MONITORING ECOSYSTEM';
    public const CAPABILITIES = ['CLOUD_MONITORING_METRICS','CLOUD_LOGGING','CLOUD_TRACE','ALERT_POLICIES','UPTIME_CHECKS','MONITORING_DASHBOARDS'];
    private array $environment;

    public function __construct(?array $environment = null)
    {
        if ($environment !== null) { $this->environment = $environment; return; }
        $project = getenv('GOOGLE_CLOUD_PROJECT');
        $credentials = getenv('GOOGLE_APPLICATION_CREDENTIALS');
        $this->environment = ['GOOGLE_CLOUD_PROJECT'=>$project === false ? '' : $project,'GOOGLE_APPLICATION_CREDENTIALS'=>$credentials === false ? '' : $credentials];
    }

    public function metadata(): array
    {
        return ['name'=>self::NAME,'provider'=>'GOOGLE_CLOUD','capabilities'=>self::CAPABILITIES,'telemetry_collection_enabled'=>false,'live_connection_verified'=>false];
    }

    public function readiness(): array
    {
        $project = trim((string) ($this->environment['GOOGLE_CLOUD_PROJECT'] ?? ''));
        $credentials = trim((string) ($this->environment['GOOGLE_APPLICATION_CREDENTIALS'] ?? ''));
        return [
            'name'=>self::NAME,
            'status'=>($project !== '' && $credentials !== '') ? 'CONFIGURED_NOT_VERIFIED' : 'NEEDS_CONFIGURATION',
            'project_configured'=>$project !== '',
            'credentials_reference_configured'=>$credentials !== '',
            'secret_values_exposed'=>false,
            'telemetry_collection_enabled'=>false,
            'live_connection_verified'=>false,
        ];
    }
}
