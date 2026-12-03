<?php
declare(strict_types=1);
/** CORE vocabulary semantics for Franchise business relationships. */
final class RelationshipManager {
 public const PACKAGE='franchise_business_relationships_core_ecosystem';
 public const DOMAIN='Franchise business relationships';
 public const PREDICATES=[
        'franchisee_of',
        'franchises_to',
        'master_franchisee_of',
        'territory_operator_for',
 ];
 public function describe(string $p):array {
  $p=strtolower(trim($p));
  if(!in_array($p,self::PREDICATES,true)) throw new InvalidArgumentException('Predicate outside Franchise business relationships scope');
  return ['predicate'=>$p,'symmetric'=>false,'requires_evidence'=>true,'temporal'=>true];
 }
}
