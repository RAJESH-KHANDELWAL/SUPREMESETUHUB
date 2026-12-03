<?php
declare(strict_types=1);
/** CORE vocabulary semantics for Legal client and counsel. */
final class RelationshipManager {
 public const PACKAGE='legal_client_counsel_relationships_core_ecosystem';
 public const DOMAIN='Legal client and counsel';
 public const PREDICATES=[
        'client_of',
        'represents',
        'counsels',
        'retained_by',
 ];
 public function describe(string $p):array {
  $p=strtolower(trim($p));
  if(!in_array($p,self::PREDICATES,true)) throw new InvalidArgumentException('Predicate outside Legal client and counsel scope');
  return ['predicate'=>$p,'symmetric'=>false,'requires_evidence'=>true,'temporal'=>true];
 }
}
