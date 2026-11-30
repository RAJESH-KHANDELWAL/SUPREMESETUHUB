<?php
/** Shared Apple API inventory-backed manager. */
final class AppleAPIFamilyManager {
 public function status(): array {
  $id=basename(__DIR__);$id=substr($id,6,-15); // strip apple_ and _api_ecosystem
  $data=json_decode((string)file_get_contents(dirname(__DIR__).'/official_api_inventory.json'),true,512,JSON_THROW_ON_ERROR);
  foreach(($data['entries']??[]) as $item)if(($item['id']??null)===$id)return ['success'=>true,'provider'=>'Apple','id'=>$id,'name'=>$item['name']??null,'kind'=>$item['kind']??null,'official_docs'=>$item['official_docs']??null,'transport'=>$item['transport']??null,'status'=>$item['status']??null,'catalog_only'=>true,'live_connection_verified'=>false,'api_calls_performed'=>0];
  throw new RuntimeException('Apple API inventory ID not found: '.$id);
 }
}
