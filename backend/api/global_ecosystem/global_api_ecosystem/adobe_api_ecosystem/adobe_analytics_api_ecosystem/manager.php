<?php
declare(strict_types=1);
return new class {
    private function contract(): array {
        $raw=file_get_contents(__DIR__.'/api_contract.json');
        if($raw===false) throw new RuntimeException('ADOBE_ANALYTICS_CONTRACT_NOT_READABLE');
        $data=json_decode($raw,true,512,JSON_THROW_ON_ERROR);
        if(($data['provider']??null)!=='adobe' || ($data['api_version']??null)!=='2.0') throw new RuntimeException('ADOBE_ANALYTICS_CONTRACT_INVALID');
        if(!is_array($data['endpoint_catalog']??null) || ($data['endpoint_catalog_count']??null)!==count($data['endpoint_catalog'])) throw new RuntimeException('ADOBE_ANALYTICS_ENDPOINT_COUNT_MISMATCH');
        return $data;
    }
    public function getMetadata(): array { return $this->contract()+['authentication_configured'=>false,'api_calls_performed'=>0]; }
    public function status(): array { return ['success'=>true]+$this->getMetadata(); }
    public function isImplementable(): bool { $m=$this->getMetadata(); return ($m['entitlement_verified']??false)===true && count($m['endpoint_catalog'])>0; }
};
