<?php
declare(strict_types=1);
return new class {
    private const FAMILIES=['adobe_acrobat_sign_api_ecosystem','adobe_commerce_api_ecosystem','adobe_creative_cloud_assets_api_ecosystem','adobe_experience_platform_api_ecosystem','adobe_firefly_services_api_ecosystem','adobe_oauth_identity_ecosystem','adobe_pdf_services_api_ecosystem','adobe_video_frameio_api_ecosystem'];
    public function listFamilies(): array {
        $items=[];
        foreach(self::FAMILIES as $name){
            $raw=file_get_contents(__DIR__.'/'.$name.'/api_contract.json');
            if($raw===false) throw new RuntimeException('ADOBE_API_CONTRACT_NOT_READABLE');
            $data=json_decode($raw,true,512,JSON_THROW_ON_ERROR);
            if(($data['provider']??null)!=='adobe') throw new RuntimeException('ADOBE_API_CONTRACT_PROVIDER_MISMATCH');
            $data['folder']=$name;$data['endpoint_catalog_count']=count($data['endpoint_catalog']??[]);
            $data['authentication_configured']=false;$data['api_calls_performed']=0;$items[]=$data;
        }
        return $items;
    }
    public function status(): array {
        $items=$this->listFamilies();
        $count=static fn(string $key):int=>count(array_filter($items,static fn(array $x):bool=>!empty($x[$key])));
        return ['success'=>true,'provider'=>'Adobe','layer'=>'API','family_count'=>count($items),
        'official_references_recorded'=>$count('official_documentation_url'),'account_entitlements_verified'=>$count('entitlement_verified'),
        'endpoint_catalogs_populated'=>$count('endpoint_catalog'),'authentication_configured'=>false,
        'live_api_connections_verified'=>$count('live_connection_verified'),'api_calls_performed'=>0,
        'data_policy'=>'ADOBE_OFFICIAL_PUBLIC_DOCUMENTATION_ONLY','families'=>$items];
    }
};
