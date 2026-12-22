<?php
declare(strict_types=1);

/** Offline-first PHP contract for Google provider configuration. */
final class GoogleConfigManager
{
    private array $values;
    private const DEFAULTS = [
        'enabled' => false,
        'environment' => 'development',
        'project_id' => '',
        'region' => 'asia-south1',
        'default_location' => 'asia-south1',
        'credentials_path' => '',
        'request_timeout_seconds' => 30,
        'max_retries' => 3,
    ];
    private const CAPABILITIES = [
        'project_configuration',
        'location_configuration',
        'credential_reference',
        'runtime_controls',
        'environment_isolation',
        'validation',
        'secret_protection',
    ];

    public function __construct(array $overrides = [], ?array $environment = null)
    {
        $env = $environment ?? self::readEnvironment();
        $mapped = [];
        foreach ($env as $key => $value) {
            if (str_starts_with((string) $key, 'GOOGLE_')) {
                $mapped[strtolower(substr((string) $key, 7))] = self::parseValue(strtolower(substr((string) $key, 7)), $value);
            }
        }
        $this->values = array_merge(self::DEFAULTS, $overrides, $mapped);
    }

    private static function readEnvironment(): array
    {
        $result = [];
        foreach (['GOOGLE_ENABLED','GOOGLE_ENVIRONMENT','GOOGLE_PROJECT_ID','GOOGLE_REGION','GOOGLE_DEFAULT_LOCATION','GOOGLE_CREDENTIALS_PATH','GOOGLE_REQUEST_TIMEOUT_SECONDS','GOOGLE_MAX_RETRIES'] as $key) {
            $value = getenv($key);
            if ($value !== false) $result[$key] = $value;
        }
        return $result;
    }

    private static function parseValue(string $key, mixed $value): mixed
    {
        if ($key === 'enabled') {
            if (is_bool($value)) return $value;
            $parsed = filter_var($value, FILTER_VALIDATE_BOOLEAN, FILTER_NULL_ON_FAILURE);
            return $parsed ?? $value;
        }
        if (in_array($key, ['request_timeout_seconds','max_retries'], true) && is_numeric($value)) return (int) $value;
        return $value;
    }

    private function errors(): array
    {
        $errors = [];
        $allowed = ['development','testing','staging','production'];
        if (!in_array($this->values['environment'] ?? null, $allowed, true)) $errors[] = 'environment is unsupported';
        if (!is_bool($this->values['enabled'] ?? null)) $errors[] = 'enabled must be boolean';
        $timeout = $this->values['request_timeout_seconds'] ?? null;
        if (!is_int($timeout) || $timeout < 1 || $timeout > 300) $errors[] = 'request_timeout_seconds must be from 1 to 300';
        $retries = $this->values['max_retries'] ?? null;
        if (!is_int($retries) || $retries < 0 || $retries > 10) $errors[] = 'max_retries must be from 0 to 10';
        $project = $this->values['project_id'] ?? '';
        if ($project !== '' && (!is_string($project) || strlen($project) < 6 || strlen($project) > 30 || !preg_match('/^[a-z][a-z0-9-]+$/', $project))) {
            $errors[] = 'project_id must be a valid lowercase Google Cloud project ID';
        }
        return $errors;
    }

    public function initialize(): array
    {
        $safe = $this->values;
        foreach (['credentials_path','client_secret','private_key','api_key','token'] as $secretKey) {
            if (array_key_exists($secretKey, $safe)) $safe[$secretKey] = '[REDACTED]';
        }
        $errors = $this->errors();
        return ['namespace'=>'google','values'=>$safe,'valid'=>$errors === [],'errors'=>$errors];
    }

    public function get(string $key, mixed $default = null): mixed
    {
        if (in_array(strtolower($key), ['client_secret','private_key','api_key','token'], true)) return $default;
        return $this->values[$key] ?? $default;
    }

    public function diagnostics(): array
    {
        return ['namespace'=>'google','configuration_valid'=>$this->errors() === [],'secret_values_exposed'=>false];
    }

    public function catalog(): array
    {
        return ['name'=>'GOOGLE CONFIG ECOSYSTEM','namespace'=>'google','version'=>'1.0','capabilities'=>self::CAPABILITIES];
    }
}
