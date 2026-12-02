<?php
/** Global Cloud API read-only registry. */
declare(strict_types=1);
final class GlobalCloudApiManager {
    public function providers(): array { return json_decode((string) file_get_contents(__DIR__.'/official_api_registry.json'), true, 512, JSON_THROW_ON_ERROR)['providers']; }
    public function getProvider(string $id): ?array { foreach($this->providers() as $p) if($p['provider_id']===strtolower(trim($id))) return $p; return null; }
    public function status(): array { return ['ecosystem_id'=>'GLOBAL-CLOUD-API-ECOSYSTEM','provider_count'=>count($this->providers()),'integration_status'=>'NOT_CONFIGURED','live_connections'=>0,'network_calls_enabled'=>false]; }
}
