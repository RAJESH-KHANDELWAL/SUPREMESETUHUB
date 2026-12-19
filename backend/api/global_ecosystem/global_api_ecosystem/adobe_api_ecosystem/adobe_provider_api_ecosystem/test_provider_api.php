<?php
declare(strict_types=1);
$root=dirname(__DIR__,6);
$file=$root.'/backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem/adobe_provider_api_ecosystem/official_sources.json';
if(!is_file($file)){fwrite(STDERR,"Adobe provider API registry missing.\n");exit(1);}
$data=json_decode((string)file_get_contents($file),true,512,JSON_THROW_ON_ERROR);
if(($data['provider']??null)!=='Adobe'||($data['classification']??null)!=='adobe_owned_public_api_catalog_metadata_only') throw new RuntimeException('Invalid Adobe provider classification.');
$sources=$data['sources']??null;
if(!is_array($sources)||$sources===[]) throw new RuntimeException('Official Adobe sources must be non-empty.');
$ids=[];
foreach($sources as $source){
 $id=$source['source_id']??''; $url=$source['url']??''; $host=strtolower((string)parse_url($url,PHP_URL_HOST));
 if(!is_string($id)||$id===''||in_array($id,$ids,true)) throw new RuntimeException('Adobe source IDs must be unique and non-empty.');
 $ids[]=$id;
 if(parse_url($url,PHP_URL_SCHEME)!=='https'||!($host==='adobe.com'||str_ends_with($host,'.adobe.com'))) throw new RuntimeException('Unsafe or non-Adobe source: '.$url);
 if(($source['owner']??null)!=='Adobe') throw new RuntimeException('Source owner must be Adobe.');
}
$rules=strtolower(implode(' ',$data['evidence_rules']??[]));
if(!str_contains($rules,'not a complete machine-readable inventory')||!str_contains($rules,'not proof of entitlement')) throw new RuntimeException('Provider evidence limitations missing.');
$required=['adobe_developer_api_catalog','adobe_developer_console_api_services','adobe_experience_platform_api_reference'];
if(array_diff($required,$ids)!==[]) throw new RuntimeException('Required official Adobe sources missing.');
echo 'ADOBE PROVIDER API PHP CONTRACTS: PASS ('.count($sources)." official sources)\n";
