<?php
/** Tata Communications Cloud API read-only package facade. */
declare(strict_types=1);
final class TataCommunicationsCloudAPIManager {
    public function provider(): array { return json_decode((string) file_get_contents(__DIR__.'/provider.json'), true, 512, JSON_THROW_ON_ERROR); }
    public function modules(): array { return ["providers","authentication","clients","endpoints","adapters","schemas","rate_limits","webhooks"]; }
    public function status(): array { $p=$this->provider(); return ['provider_id'=>$p['id'],'layer'=>'API','status'=>$p['api_status'],'live_connection_verified'=>false,'module_count'=>count($this->modules())]; }
}
