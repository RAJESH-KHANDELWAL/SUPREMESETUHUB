<?php
declare(strict_types=1);
require_once dirname(__DIR__) . '/manager.php';

/** Metadata-only provider facade; no external API calls are performed. */
final class AlibabaQwenAPIProviderManager {
    public function status(): array {
        $provider = (new GlobalAIAPIManager())->getProvider('alibaba_cloud');
        return $provider === null
            ? ['success'=>false,'error'=>'PROVIDER_NOT_REGISTERED','provider_id'=>'alibaba_cloud']
            : ['success'=>true,'provider'=>$provider,'runtime_execution_enabled'=>false];
    }
}
