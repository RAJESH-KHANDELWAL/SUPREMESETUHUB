<?php
declare(strict_types=1);

/** Injected-client boundary for Google Cloud DNS; no SDK or credentials are loaded here. */
final class GoogleDNSEcosystem
{
    public const PROVIDER_ID = 'google';
    public const DISPLAY_NAME = 'Google Cloud DNS';
    public const CAPABILITIES = ['authoritative-dns','managed-zones','record-sets'];
    private ?object $client;

    public function __construct(?object $client = null) { $this->client = $client; }

    public function describe(): array
    {
        return [
            'provider_id'=>self::PROVIDER_ID,
            'display_name'=>self::DISPLAY_NAME,
            'capabilities'=>self::CAPABILITIES,
            'connection_status'=>$this->client === null ? 'not_configured' : 'client_injected_not_verified',
            'live_connection_verified'=>false,
        ];
    }

    public function listRecords(string $zoneId): mixed
    {
        if (trim($zoneId) === '') throw new InvalidArgumentException('zone_id is required');
        if ($this->client === null) throw new RuntimeException('Google Cloud DNS client is not configured');
        if (!method_exists($this->client, 'listRecords')) throw new LogicException('Injected client must implement listRecords');
        return $this->client->listRecords(trim($zoneId));
    }

    public function applyChange(string $zoneId, string $action, array $record, bool $approved = false): mixed
    {
        if (trim($zoneId) === '') throw new InvalidArgumentException('zone_id is required');
        if (!in_array($action, ['CREATE','UPDATE','DELETE'], true)) throw new InvalidArgumentException('Unsupported DNS action');
        $name = $record['name'] ?? '';
        $type = strtoupper((string) ($record['type'] ?? ''));
        $value = $record['value'] ?? '';
        $ttl = $record['ttl'] ?? 300;
        if (!is_string($name) || trim($name) === '') throw new InvalidArgumentException('DNS record name is required');
        if (!in_array($type, ['A','AAAA','CNAME','MX','TXT','NS','SRV','CAA','PTR'], true)) throw new InvalidArgumentException('Unsupported DNS record type');
        if (!is_string($value) || trim($value) === '') throw new InvalidArgumentException('DNS record value is required');
        if (!is_int($ttl) || $ttl < 60 || $ttl > 86400) throw new InvalidArgumentException('ttl must be between 60 and 86400 seconds');
        if (!$approved) throw new RuntimeException('Explicit approval is required for DNS mutations');
        if ($this->client === null) throw new RuntimeException('Google Cloud DNS client is not configured');
        if (!method_exists($this->client, 'applyChange')) throw new LogicException('Injected client must implement applyChange');
        return $this->client->applyChange(trim($zoneId), $action, ['name'=>rtrim(trim($name),'.'),'type'=>$type,'value'=>trim($value),'ttl'=>$ttl]);
    }
}
