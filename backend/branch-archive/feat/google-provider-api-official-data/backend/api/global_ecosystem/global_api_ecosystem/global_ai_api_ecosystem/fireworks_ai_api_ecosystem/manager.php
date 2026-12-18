<?php
declare(strict_types=1);
require_once dirname(__DIR__) . '/manager.php';

/** Metadata-only provider facade; no external API calls are performed. */
final class FireworksAPIProviderManager {
    public function status(): array {
        $provider = (new GlobalAIAPIManager())->getProvider('fireworks');
        return $provider === null
            ? ['success'=>false,'error'=>'PROVIDER_NOT_REGISTERED','provider_id'=>'fireworks']
            : ['success'=>true,'provider'=>$provider,'runtime_execution_enabled'=>false];
    }
}
