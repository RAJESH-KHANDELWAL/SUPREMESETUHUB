<?php
declare(strict_types=1);

namespace Adobe\Shared;

use Closure;
use RuntimeException;

/**
 * Adobe IMS OAuth Server-to-Server client_credentials token provider.
 * Keep client secrets server-side; scopes must come from the configured
 * Adobe Developer Console credential and must never be guessed.
 */
final class AdobeOAuthServerToServerTokenProvider
{
    private const TOKEN_URL = 'https://ims-na1.adobelogin.com/ims/token/v3';

    private string $clientId;
    private string $clientSecret;
    private string $scopes;
    private int $expirySkewSeconds;
    private Closure $transport;
    private Closure $clock;
    private ?string $accessToken = null;
    private int $expiresAt = 0;

    /**
     * @param callable|null $transport Test seam returning ['status' => int, 'body' => string].
     * @param callable|null $clock Test seam returning Unix seconds.
     */
    public function __construct(
        string $clientId,
        string $clientSecret,
        string $scopes,
        int $expirySkewSeconds = 60,
        ?callable $transport = null,
        ?callable $clock = null
    ) {
        $this->clientId = trim($clientId);
        $this->clientSecret = trim($clientSecret);
        $this->scopes = implode(',', array_filter(array_map('trim', explode(',', $scopes))));
        if ($this->clientId === '' || $this->clientSecret === '' || $this->scopes === '') {
            throw new RuntimeException('ADOBE_CLIENT_ID, ADOBE_CLIENT_SECRET and ADOBE_SCOPES are required');
        }
        if ($expirySkewSeconds < 0) {
            throw new RuntimeException('Invalid Adobe OAuth expiry skew');
        }
        $this->expirySkewSeconds = $expirySkewSeconds;
        $this->transport = $transport !== null
            ? Closure::fromCallable($transport)
            : Closure::fromCallable([$this, 'sendTokenRequest']);
        $this->clock = $clock !== null ? Closure::fromCallable($clock) : static fn(): int => time();
    }

    public static function fromEnvironment(): self
    {
        return new self(
            (string) getenv('ADOBE_CLIENT_ID'),
            (string) getenv('ADOBE_CLIENT_SECRET'),
            (string) getenv('ADOBE_SCOPES')
        );
    }

    public function getAccessToken(): string
    {
        $now = (int) ($this->clock)();
        if ($this->accessToken !== null && $now < $this->expiresAt) {
            return $this->accessToken;
        }

        $payload = http_build_query([
            'grant_type' => 'client_credentials',
            'client_id' => $this->clientId,
            'client_secret' => $this->clientSecret,
            'scope' => $this->scopes,
        ], '', '&', PHP_QUERY_RFC3986);

        try {
            $response = ($this->transport)(self::TOKEN_URL, $payload);
        } catch (\Throwable $exception) {
            throw new RuntimeException('Adobe IMS token request failed');
        }
        if (!is_array($response) || ($response['status'] ?? 0) < 200 || ($response['status'] ?? 0) >= 300) {
            throw new RuntimeException('Adobe IMS token request failed');
        }

        try {
            $data = json_decode((string) ($response['body'] ?? ''), true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new RuntimeException('Adobe IMS returned an invalid token response');
        }
        $token = $data['access_token'] ?? null;
        $tokenType = strtolower((string) ($data['token_type'] ?? 'bearer'));
        $expiresIn = filter_var($data['expires_in'] ?? null, FILTER_VALIDATE_INT);
        if (!is_string($token) || $token === '' || $tokenType !== 'bearer' || $expiresIn === false || $expiresIn <= 0) {
            throw new RuntimeException('Adobe IMS returned an invalid token response');
        }

        $this->accessToken = $token;
        $this->expiresAt = (int) ($this->clock)() + max(0, $expiresIn - $this->expirySkewSeconds);
        return $token;
    }

    /** @return array{status:int,body:string} */
    private function sendTokenRequest(string $url, string $payload): array
    {
        if (!function_exists('curl_init')) {
            throw new RuntimeException('PHP cURL extension is required for Adobe OAuth');
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new RuntimeException('Adobe OAuth transport initialization failed');
        }
        curl_setopt_array($handle, [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload,
            CURLOPT_HTTPHEADER => [
                'Accept: application/json',
                'Content-Type: application/x-www-form-urlencoded',
            ],
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_CONNECTTIMEOUT => 10,
            CURLOPT_TIMEOUT => 15,
            CURLOPT_FOLLOWLOCATION => false,
            CURLOPT_SSL_VERIFYPEER => true,
            CURLOPT_SSL_VERIFYHOST => 2,
        ]);
        $body = curl_exec($handle);
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $failed = $body === false;
        curl_close($handle);
        if ($failed) {
            throw new RuntimeException('Adobe OAuth transport failed');
        }
        return ['status' => $status, 'body' => (string) $body];
    }
}
