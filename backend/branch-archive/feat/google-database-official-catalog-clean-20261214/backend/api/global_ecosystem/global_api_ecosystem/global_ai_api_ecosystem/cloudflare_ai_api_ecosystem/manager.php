<?php
declare(strict_types=1);
require_once dirname(__DIR__) . '/manager.php';
/** Metadata-only provider facade; no external API calls are performed. */
final class CloudflareAPIProviderManager {
    public function status(): array {
        $provider = (new GlobalAIAPIManager())->getProvider('cloudflare');
        return $provider === null
            ? ['success'=>false,'error'=>'PROVIDER_NOT_REGISTERED','provider_id'=>'cloudflare']
            : ['success'=>true,'provider'=>$provider,'runtime_execution_enabled'=>false];
    }
}
