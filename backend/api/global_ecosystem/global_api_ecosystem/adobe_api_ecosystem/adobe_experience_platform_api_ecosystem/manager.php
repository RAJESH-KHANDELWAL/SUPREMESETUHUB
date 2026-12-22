<?php
declare(strict_types=1);
return new class {
    private function contract(): array {
        $raw=file_get_contents(__DIR__.'/api_contract.json');
        if($raw===false) throw new RuntimeException('ADOBE_API_CONTRACT_NOT_READABLE');
        $data=json_decode($raw,true,512,JSON_THROW_ON_ERROR);
        if(($data['provider']??null)!=='adobe') throw new RuntimeException('ADOBE_API_CONTRACT_PROVIDER_MISMATCH');
        if(!is_array($data['endpoint_catalog']??null)) throw new RuntimeException('ADOBE_ENDPOINT_CATALOG_MUST_BE_A_LIST');
        return $data;
    }
    public function getMetadata(): array {
        $data=$this->contract();
        return $data+['endpoint_catalog_count'=>count($data['endpoint_catalog']),'authentication_configured'=>false,'api_calls_performed'=>0];
    }
    public function status(): array { return ['success'=>true]+$this->getMetadata(); }
    public function isImplementable(): bool {
        $m=$this->getMetadata();
        return ($m['entitlement_verified']??false)===true && count($m['endpoint_catalog'])>0;
    }
};
