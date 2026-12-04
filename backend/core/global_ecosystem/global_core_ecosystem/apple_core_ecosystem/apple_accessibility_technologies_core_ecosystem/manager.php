<?php
/** Apple Core family catalog manager; resolves apple-prefixed IDs. */
final class AppleCoreOfferingManager {
 public function status(): array {
  $slug=basename(__DIR__);$slug=substr($slug,6,-15);$ids=[$slug,'apple_'.$slug];
  $data=json_decode((string)file_get_contents(dirname(__DIR__).'/official_offerings_inventory.json'),true,512,JSON_THROW_ON_ERROR);
  foreach(($data['categories']??[]) as $cat)foreach(($cat['items']??[]) as $item)if(in_array(($item['id']??null),$ids,true))return ['success'=>true,'provider'=>'Apple','offering_id'=>$item['id'],'name'=>$item['name']??null,'kind'=>$item['kind']??null,'official_source_url'=>$item['official_source_url']??null,'regional_availability'=>$item['regional_availability']??null,'lifecycle_status'=>$item['lifecycle_status']??null,'api_relationship'=>$item['api_relationship']??null,'catalog_only'=>true,'live_connection_verified'=>false,'api_calls_performed'=>0];
  throw new RuntimeException('Apple Core offering not found: '.$slug);
 }
}
