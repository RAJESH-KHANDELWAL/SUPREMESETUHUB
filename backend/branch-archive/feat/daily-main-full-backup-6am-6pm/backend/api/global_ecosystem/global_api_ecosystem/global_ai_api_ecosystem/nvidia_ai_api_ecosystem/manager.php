<?php
declare(strict_types=1);
require_once dirname(__DIR__) . '/manager.php';
/** Metadata-only provider facade; no external API calls are performed. */
final class NVIDIAAPIProviderManager {
    public function status(): array {
        $provider = (new GlobalAIAPIManager())->getProvider('nvidia');
        return $provider === null
            ? ['success'=>false,'error'=>'PROVIDER_NOT_REGISTERED','provider_id'=>'nvidia']
            : ['success'=>true,'provider'=>$provider,'runtime_execution_enabled'=>false];
    }
}
