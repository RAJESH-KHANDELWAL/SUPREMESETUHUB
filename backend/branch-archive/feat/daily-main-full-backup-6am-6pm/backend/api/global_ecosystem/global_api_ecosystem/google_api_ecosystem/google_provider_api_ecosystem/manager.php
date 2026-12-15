<?php
declare(strict_types=1);

/** Google-owned public API Discovery Directory interface. */
final class GoogleProviderAPIManager
{
    public const DIRECTORY_URL = 'https://www.googleapis.com/discovery/v1/apis';
    public const DOCUMENTATION_URL = 'https://developers.google.com/discovery/v1/getting_started';

    public static function status(): array
    {
        return [
            'provider' => 'Google',
            'layer' => 'API',
            'source' => 'Google API Discovery Service',
            'directory_url' => self::DIRECTORY_URL,
            'documentation_url' => self::DOCUMENTATION_URL,
            'data_policy' => 'GOOGLE_OFFICIAL_PUBLIC_DATA_ONLY',
            'network_request_performed' => false,
            'live_product_api_connection_verified' => false,
        ];
    }

    public static function normalizeDirectory(array $document): array
    {
        $items = $document['items'] ?? [];
        if (!is_array($items)) {
            throw new InvalidArgumentException('DISCOVERY_ITEMS_MUST_BE_A_LIST');
        }
        $normalized = [];
        $seen = [];
        foreach ($items as $item) {
            if (!is_array($item)) {
                continue;
            }
            $id = $item['id'] ?? null;
            $name = $item['name'] ?? null;
            $version = $item['version'] ?? null;
            if (!is_string($id) || trim($id) === ''
                || !is_string($name) || trim($name) === ''
                || !is_string($version) || trim($version) === ''
                || isset($seen[$id])) {
                continue;
            }
            $seen[$id] = true;
            $normalized[] = [
                'api_id' => $id,
                'api_name' => $name,
                'version' => $version,
                'title' => $item['title'] ?? null,
                'description' => $item['description'] ?? null,
                'discovery_rest_url' => $item['discoveryRestUrl'] ?? null,
                'documentation_url' => $item['documentationLink'] ?? null,
                'preferred' => $item['preferred'] ?? null,
                'source_url' => self::DIRECTORY_URL,
                'verification_status' => 'OFFICIAL_DIRECTORY_ENTRY',
                'live_connection_verified' => false,
            ];
        }
        return $normalized;
    }

    public static function fetchDirectory(int $timeoutSeconds = 15): array
    {
        if ($timeoutSeconds <= 0) {
            throw new InvalidArgumentException('DISCOVERY_TIMEOUT_MUST_BE_POSITIVE');
        }
        $context = stream_context_create([
            'http' => [
                'method' => 'GET',
                'timeout' => $timeoutSeconds,
                'header' => "Accept: application/json\r\n",
                'ignore_errors' => true
            ]
        ]);
        $body = @file_get_contents(self::DIRECTORY_URL, false, $context);
        if ($body === false) {
            throw new RuntimeException('GOOGLE_DISCOVERY_DIRECTORY_FETCH_FAILED');
        }
        $statusLine = $http_response_header[0] ?? '';
        if (!preg_match('/\\s2[0-9]{2}\\s/', $statusLine)) {
            throw new RuntimeException('GOOGLE_DISCOVERY_DIRECTORY_HTTP_ERROR');
        }
        if (strlen($body) > 10485760) {
            throw new RuntimeException('GOOGLE_DISCOVERY_DIRECTORY_RESPONSE_TOO_LARGE');
        }
        $document = json_decode($body, true);
        if (!is_array($document) || !is_array($document['items'] ?? [])) {
            throw new RuntimeException('GOOGLE_DISCOVERY_DIRECTORY_INVALID_DOCUMENT');
        }
        return $document;
    }

    public static function fetchApis(int $timeoutSeconds = 15): array
    {
        return self::normalizeDirectory(self::fetchDirectory($timeoutSeconds));
    }
}
