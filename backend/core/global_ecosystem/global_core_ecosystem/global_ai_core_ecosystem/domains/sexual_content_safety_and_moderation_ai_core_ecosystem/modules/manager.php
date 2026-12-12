<?php
declare(strict_types=1);
/** Domain module manager for Sexual Content Safety and Moderation AI; metadata/contracts only. */
final class DomainModuleManager {
 public const DOMAIN_ID='SEXUAL_CONTENT_SAFETY_AND_MODERATION_AI'; public const DOMAIN_NAME='Sexual Content Safety and Moderation AI'; public const LAYER='CORE';
 private const MODULES=[['id'=>'taxonomy','path'=>'taxonomy/','description'=>'Canonical domain scope and classification.','status'=>'CATALOG_DEFINED'],['id'=>'capabilities','path'=>'capabilities/','description'=>'Capability catalogue and maturity metadata.','status'=>'CATALOG_DEFINED'],['id'=>'knowledge','path'=>'knowledge/','description'=>'Knowledge provenance and evidence requirements.','status'=>'CATALOG_DEFINED'],['id'=>'workflows','path'=>'workflows/','description'=>'Domain workflows and human approval points.','status'=>'CATALOG_DEFINED'],['id'=>'governance','path'=>'governance/','description'=>'Age assurance, consent, rights, lawful scope and child-safety controls.','status'=>'CATALOG_DEFINED'],['id'=>'schemas','path'=>'schemas/','description'=>'Versioned data contracts.','status'=>'CATALOG_DEFINED'],['id'=>'services','path'=>'services/','description'=>'Provider-neutral service contracts.','status'=>'CATALOG_DEFINED']];
 public static function status(): array{return ['success'=>true,'layer'=>self::LAYER,'domain_id'=>self::DOMAIN_ID,'module_count'=>count(self::MODULES),'metadata_only'=>true];}
 public static function listModules(): array{return self::MODULES;}
 public static function getModule(string $id): ?array{foreach(self::MODULES as $m){if($m['id']===$id)return $m;}return null;}
 public static function validateModule(string $id): array{$m=self::getModule($id);return ['valid'=>$m!==null,'module'=>$m];}
}
