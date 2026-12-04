<?php
declare(strict_types=1);
/** Capabilities module manager for Relationships Intimacy and Adult Wellness AI. */
final class ModuleManager {
 public const MODULE_ID='capabilities';
 public const DOMAIN_ID='RELATIONSHIPS_INTIMACY_AND_ADULT_WELLNESS_AI';
 public const LAYER='CORE';
 public static function getMetadata(): array {
  $raw=file_get_contents(__DIR__.'/module.json');
  if($raw===false) throw new RuntimeException('CORE module catalog missing');
  $data=json_decode($raw,true,512,JSON_THROW_ON_ERROR);
  if(($data['module_id']??null)!==self::MODULE_ID || ($data['domain_id']??null)!==self::DOMAIN_ID) throw new RuntimeException('CORE module catalog identity mismatch');
  return $data;
 }
 public static function status(): array { $data=self::getMetadata(); return ['success'=>true,'layer'=>self::LAYER,'domain_id'=>self::DOMAIN_ID,'module_id'=>self::MODULE_ID,'status'=>$data['status'],'metadata_only'=>true]; }
 public static function validate(): array { $data=self::getMetadata(); $required=['module_id','domain_id','purpose','status']; $missing=[]; foreach($required as $key){if(empty($data[$key]))$missing[]=$key;} return ['valid'=>count($missing)===0,'missing'=>$missing]; }
}
