<?php
declare(strict_types=1);
/** CORE vocabulary semantics for Government and citizen. */
final class RelationshipManager {
 public const PACKAGE='government_citizen_relationships_core_ecosystem';
 public const DOMAIN='Government and citizen';
 public const PREDICATES=[
        'citizen_of',
        'resident_registered_with',
        'public_official_for',
        'agency_of',
 ];
 public function describe(string $p):array {
  $p=strtolower(trim($p));
  if(!in_array($p,self::PREDICATES,true)) throw new InvalidArgumentException('Predicate outside Government and citizen scope');
  return ['predicate'=>$p,'symmetric'=>false,'requires_evidence'=>true,'temporal'=>true];
 }
}
