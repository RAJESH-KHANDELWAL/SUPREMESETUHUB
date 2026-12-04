<?php
declare(strict_types=1);
/** CORE vocabulary semantics for Insurance policyholder and insurer. */
final class RelationshipManager {
 public const PACKAGE='insurance_policyholder_relationships_core_ecosystem';
 public const DOMAIN='Insurance policyholder and insurer';
 public const PREDICATES=[
        'policyholder_of',
        'insures',
        'beneficiary_of',
        'claims_against',
 ];
 public function describe(string $p):array {
  $p=strtolower(trim($p));
  if(!in_array($p,self::PREDICATES,true)) throw new InvalidArgumentException('Predicate outside Insurance policyholder and insurer scope');
  return ['predicate'=>$p,'symmetric'=>false,'requires_evidence'=>true,'temporal'=>true];
 }
}
