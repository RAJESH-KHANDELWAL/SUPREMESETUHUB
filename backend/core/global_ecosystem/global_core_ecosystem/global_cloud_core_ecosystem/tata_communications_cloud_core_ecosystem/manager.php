<?php
/** Tata Communications Cloud CORE read-only package facade. */
declare(strict_types=1);
final class TataCommunicationsCloudCOREManager {
    public function provider(): array { return json_decode((string) file_get_contents(__DIR__.'/provider.json'), true, 512, JSON_THROW_ON_ERROR); }
    public function modules(): array { return ["authentication","capabilities","docs","events","lifecycle","models","schemas","security","services","tests"]; }
    public function status(): array { $p=$this->provider(); return ['provider_id'=>$p['id'],'layer'=>'CORE','status'=>$p['core_status'],'live_connection_verified'=>false,'module_count'=>count($this->modules())]; }
}
