<?php
declare(strict_types=1);

final class AdobeStockApiError extends RuntimeException
{
    public function __construct(string $message, public readonly ?int $statusCode = null)
    {
        parent::__construct($message);
    }
}

final class AdobeStockClient
{
    private array $contract;
    private ?Closure $tokenProvider;
    private ?Closure $transport;

    /**
     * $tokenProvider returns an IMS bearer token.
     * $transport is an optional test seam: fn(url, method, headers, body, timeout): array.
     */
    public function __construct(
        private readonly string $apiKey,
        private readonly string $product,
        ?callable $tokenProvider = null,
        ?string $contractPath = null,
        private readonly int $timeout = 20,
        ?callable $transport = null
    ) {
        if (trim($apiKey) === '' || trim($product) === '' || $timeout <= 0) {
            throw new InvalidArgumentException('Adobe Stock API key, product and positive timeout are required');
        }
        $path = $contractPath ?? __DIR__ . '/api_contract.json';
        $raw = file_get_contents($path);
        if ($raw === false) throw new AdobeStockApiError('Adobe Stock API contract could not be loaded');
        $contract = json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
        if (($contract['provider'] ?? null) !== 'adobe' || ($contract['family_id'] ?? null) !== 'stock'
            || !is_array($contract['endpoint_catalog'] ?? null)) {
            throw new AdobeStockApiError('Adobe Stock API contract identity or catalog is invalid');
        }
        $this->contract = $contract;
        $this->tokenProvider = $tokenProvider !== null ? Closure::fromCallable($tokenProvider) : null;
        $this->transport = $transport !== null ? Closure::fromCallable($transport) : null;
    }

    private function token(): string
    {
        if ($this->tokenProvider === null) throw new InvalidArgumentException('This Adobe Stock operation requires an IMS bearer-token provider');
        $token = ($this->tokenProvider)();
        if (!is_string($token) || $token === '') throw new AdobeStockApiError('Adobe Stock bearer-token provider returned no token');
        return $token;
    }

    public function requestOperation(
        string $operation,
        array $pathParams = [],
        array $queryParams = [],
        ?array $jsonBody = null,
        ?string $rawBody = null,
        ?string $contentType = null,
        bool $includeOptionalBearer = false,
        ?string $downloadUrl = null
    ): array {
        $matches = array_values(array_filter(
            $this->contract['endpoint_catalog'],
            static fn(array $item): bool => ($item['operation'] ?? null) === $operation
        ));
        if (count($matches) !== 1) throw new InvalidArgumentException('Unknown or ambiguous Adobe Stock operation');
        $endpoint = $matches[0];
        $method = strtoupper((string) ($endpoint['method'] ?? ''));
        if (!in_array($method, ['GET', 'POST', 'DELETE'], true)) throw new InvalidArgumentException('Unsupported Adobe Stock HTTP method');
        if ($jsonBody !== null && $rawBody !== null) throw new InvalidArgumentException('Supply JSON body or raw body, not both');
        if ($method !== 'POST' && ($jsonBody !== null || $rawBody !== null)) throw new InvalidArgumentException('Only Adobe Stock POST operations accept a request body');

        $access = $this->contract['access_restrictions'];
        $required = $access['bearer_token_required_for'] ?? [];
        $optional = $access['bearer_token_optional_for'] ?? [];
        $headers = ['Accept: application/json', 'x-api-key: ' . $this->apiKey, 'x-Product: ' . $this->product];
        $token = null;
        if (in_array($operation, $required, true) || (in_array($operation, $optional, true) && $includeOptionalBearer)) {
            $token = $this->token();
            if ($operation !== 'licensed_asset_download_get') $headers[] = 'Authorization: Bearer ' . $token;
        } elseif (!in_array($operation, $optional, true) && $operation !== 'licensed_asset_download_get') {
            throw new AdobeStockApiError('Operation authentication policy is missing from the contract');
        }

        if ($operation === 'licensed_asset_download_get') {
            if ($downloadUrl === null) throw new InvalidArgumentException('Use the exact download URL returned by Adobe Content/License');
            $parts = parse_url($downloadUrl);
            if (($parts['scheme'] ?? null) !== 'https' || ($parts['host'] ?? null) !== 'stock.adobe.com'
                || !str_starts_with((string) ($parts['path'] ?? ''), '/Rest/Libraries/Download/')) {
                throw new InvalidArgumentException('Adobe Stock download URL must be the exact HTTPS stock.adobe.com download URL');
            }
            $token = $this->token();
            parse_str((string) ($parts['query'] ?? ''), $query);
            $query['token'] = $token;
            $url = 'https://stock.adobe.com' . $parts['path'] . '?' . http_build_query($query, '', '&', PHP_QUERY_RFC3986);
            $headers = ['Accept: application/octet-stream'];
        } else {
            $path = (string) ($endpoint['path'] ?? '');
            if (!str_starts_with($path, '/') || str_contains($path, '://') || in_array('..', explode('/', $path), true)) {
                throw new InvalidArgumentException('Unsafe Adobe Stock contract path');
            }
            preg_match_all('/\{([A-Za-z][A-Za-z0-9_]*)\}/', $path, $matchesInPath);
            $placeholders = $matchesInPath[1] ?? [];
            if (array_diff($placeholders, array_keys($pathParams)) || array_diff(array_keys($pathParams), $placeholders)) {
                throw new InvalidArgumentException('Adobe Stock path parameter mismatch');
            }
            foreach ($placeholders as $key) {
                if (!is_string($pathParams[$key]) || $pathParams[$key] === '') throw new InvalidArgumentException('Adobe Stock path parameters must be non-empty strings');
                $path = str_replace('{' . $key . '}', rawurlencode($pathParams[$key]), $path);
            }
            $base = (string) ($endpoint['base_url'] ?? '');
            $host = parse_url($base, PHP_URL_HOST);
            if (parse_url($base, PHP_URL_SCHEME) !== 'https' || !in_array($host, ['stock.adobe.io', 'stock.adobe.com'], true)) {
                throw new InvalidArgumentException('Unapproved Adobe Stock API host in contract');
            }
            $url = rtrim($base, '/') . $path;
            if ($queryParams) $url .= '?' . http_build_query($queryParams, '', '&', PHP_QUERY_RFC3986);
        }

        $body = $rawBody;
        if ($jsonBody !== null) {
            $body = json_encode($jsonBody, JSON_THROW_ON_ERROR);
            $contentType = $contentType ?? 'application/json';
        }
        if ($contentType !== null) $headers[] = 'Content-Type: ' . $contentType;
        if ($this->transport !== null) {
            $response = ($this->transport)($url, $method, $headers, $body, $this->timeout);
            if (!is_array($response) || !isset($response['status'])) throw new AdobeStockApiError('Invalid Adobe Stock transport response');
            $status = (int) $response['status'];
            $responseBody = (string) ($response['body'] ?? '');
            $responseHeaders = (array) ($response['headers'] ?? []);
        } else {
            if (!function_exists('curl_init')) throw new AdobeStockApiError('PHP cURL extension is required for Adobe Stock API calls');
            $handle = curl_init($url);
            if ($handle === false) throw new AdobeStockApiError('Adobe Stock transport initialization failed');
            curl_setopt_array($handle, [
                CURLOPT_CUSTOMREQUEST => $method,
                CURLOPT_POSTFIELDS => $body,
                CURLOPT_HTTPHEADER => $headers,
                CURLOPT_RETURNTRANSFER => true,
                CURLOPT_HEADER => true,
                CURLOPT_CONNECTTIMEOUT => min(10, $this->timeout),
                CURLOPT_TIMEOUT => $this->timeout,
                CURLOPT_FOLLOWLOCATION => false,
                CURLOPT_SSL_VERIFYPEER => true,
                CURLOPT_SSL_VERIFYHOST => 2,
            ]);
            $raw = curl_exec($handle);
            $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
            $headerSize = (int) curl_getinfo($handle, CURLINFO_HEADER_SIZE);
            $failed = $raw === false;
            curl_close($handle);
            if ($failed) throw new AdobeStockApiError('Adobe Stock API transport failed');
            $responseHeaders = substr((string) $raw, 0, $headerSize);
            $responseBody = substr((string) $raw, $headerSize);
        }
        if ($status >= 400) throw new AdobeStockApiError('Adobe Stock API returned HTTP ' . $status, $status);
        $decoded = json_decode($responseBody, true);
        return ['status_code' => $status, 'headers' => $responseHeaders, 'body' => json_last_error() === JSON_ERROR_NONE ? $decoded : $responseBody];
    }
}
