<?php
declare(strict_types=1);

/** Offline-first Google integration metadata and configuration-readiness contract. */
final class GoogleIntegrationEcosystem
{
    public const NAME = 'GOOGLE INTEGRATION ECOSYSTEM';
    public const CAPABILITIES = ['GOOGLE_OAUTH','GMAIL','GOOGLE_DRIVE','GOOGLE_CALENDAR','GOOGLE_WORKSPACE','GOOGLE_CLOUD','GOOGLE_CLOUD_DNS','GOOGLE_CLOUD_STORAGE'];
    private array $environment;

    public function __construct(?array $environment = null) { $this->environment = $environment ?? self::readEnvironment(); }

    private static function readEnvironment(): array
    {
        $keys = ['GOOGLE_CLIENT_ID','GOOGLE_CLIENT_SECRET','GOOGLE_REDIRECT_URI','GOOGLE_CLOUD_PROJECT','GOOGLE_APPLICATION_CREDENTIALS'];
        $values = [];
        foreach ($keys as $key) { $value = getenv($key); $values[$key] = $value === false ? '' : $value; }
        return $values;
    }

    public static function validateConfig(array $config): array
    {
        $errors = [];
        $mode = $config['auth_mode'] ?? 'oauth';
        if (!in_array($mode, ['oauth','service_account','workload_identity'], true)) $errors[] = 'Unsupported Google authentication mode';
        if (isset($config['project_id']) && trim((string) $config['project_id']) === '') $errors[] = 'project_id cannot be blank';
        if (isset($config['oauth_client_id']) && trim((string) $config['oauth_client_id']) === '') $errors[] = 'oauth_client_id cannot be blank';
        if (isset($config['redirect_uri']) && !str_starts_with((string) $config['redirect_uri'], 'https://')) $errors[] = 'redirect_uri must use HTTPS';
        return $errors;
    }

    public function metadata(): array
    {
        return ['name'=>self::NAME,'capabilities'=>self::CAPABILITIES,'auth_modes'=>['oauth','service_account','workload_identity'],'live_connection_verified'=>false];
    }

    public function readiness(): array
    {
        $oauth = true;
        foreach (['GOOGLE_CLIENT_ID','GOOGLE_CLIENT_SECRET','GOOGLE_REDIRECT_URI'] as $key) $oauth = $oauth && trim((string) ($this->environment[$key] ?? '')) !== '';
        $cloud = trim((string) ($this->environment['GOOGLE_CLOUD_PROJECT'] ?? '')) !== '' && trim((string) ($this->environment['GOOGLE_APPLICATION_CREDENTIALS'] ?? '')) !== '';
        return [
            'name'=>self::NAME,
            'status'=>($oauth || $cloud) ? 'CONFIGURED_NOT_VERIFIED' : 'NEEDS_CONFIGURATION',
            'oauth_configuration_present'=>$oauth,
            'cloud_configuration_present'=>$cloud,
            'live_connection_verified'=>false,
            'secret_values_exposed'=>false,
        ];
    }
}
