<?php
declare(strict_types=1);

$repoRoot = dirname(__DIR__, 9);
require_once $repoRoot . '/backend/dns/global_ecosystem/global_dns_ecosystem/google_dns/manager.php';

function expectGoogleDns(bool $condition, string $message): void { if (!$condition) throw new RuntimeException($message); }
final class GoogleDnsFakeClient {
    public array $changes = [];
    public function listRecords(string $zoneId): array { return [['zone_id'=>$zoneId,'type'=>'A']]; }
    public function applyChange(string $zoneId, string $action, array $record): array { $this->changes[] = [$zoneId,$action,$record]; return ['success'=>true,'change_id'=>'fake-change']; }
}
$adapter = new GoogleDNSEcosystem();
$description = $adapter->describe();
expectGoogleDns(($description['provider_id'] ?? null) === 'google', 'DNS provider must be Google.');
expectGoogleDns(($description['live_connection_verified'] ?? null) === false, 'DNS adapter must not claim a live connection.');
try { $adapter->listRecords(' '); throw new RuntimeException('Blank zone ID was accepted.'); } catch (InvalidArgumentException $e) { expectGoogleDns($e->getMessage() === 'zone_id is required', 'Unexpected zone validation message.'); }
try { $adapter->listRecords('zone-1'); throw new RuntimeException('Missing client was accepted.'); } catch (RuntimeException $e) { expectGoogleDns(str_contains($e->getMessage(), 'not configured'), 'Missing client must fail closed.'); }
$client = new GoogleDnsFakeClient();
$connected = new GoogleDNSEcosystem($client);
$result = $connected->applyChange('zone-1','CREATE',['name'=>'www.example.com.','type'=>'a','value'=>'192.0.2.10','ttl'=>300],true);
expectGoogleDns(($result['success'] ?? false) === true, 'Approved DNS change should delegate to injected client.');
expectGoogleDns($client->changes[0][2]['type'] === 'A', 'DNS record type must be normalized.');
echo "GOOGLE DNS PHP TESTS: PASS\n";
