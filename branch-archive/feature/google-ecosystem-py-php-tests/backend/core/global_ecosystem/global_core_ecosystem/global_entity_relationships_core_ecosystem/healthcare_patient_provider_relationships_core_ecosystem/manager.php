<?php
declare(strict_types=1);
/** CORE vocabulary semantics for Healthcare patient and provider. */
final class RelationshipManager {
 public const PACKAGE='healthcare_patient_provider_relationships_core_ecosystem';
 public const DOMAIN='Healthcare patient and provider';
 public const PREDICATES=[
        'patient_of',
        'treats',
        'care_team_member_of',
        'referred_to',
 ];
 public function describe(string $p):array {
  $p=strtolower(trim($p));
  if(!in_array($p,self::PREDICATES,true)) throw new InvalidArgumentException('Predicate outside Healthcare patient and provider scope');
  return ['predicate'=>$p,'symmetric'=>false,'requires_evidence'=>true,'temporal'=>true];
 }
}
