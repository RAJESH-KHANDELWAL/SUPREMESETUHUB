<?php
declare(strict_types=1);
require_once dirname(__DIR__) . '/manager.php';
/** Metadata-only provider facade; no external API calls are performed. */
final class MistralAPIProviderManager {
    public function status(): array {
        $provider = (new GlobalAIAPIManager())->getProvider('mistral');
        return $provider === null
            ? ['success'=>false,'error'=>'PROVIDER_NOT_REGISTERED','provider_id'=>'mistral']
            : ['success'=>true,'provider'=>$provider,'runtime_execution_enabled'=>false];
    }
}
