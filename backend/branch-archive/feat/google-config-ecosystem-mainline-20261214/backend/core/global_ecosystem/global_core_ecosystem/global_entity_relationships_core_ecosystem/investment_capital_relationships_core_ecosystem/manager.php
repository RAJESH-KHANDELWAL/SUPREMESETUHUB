<?php
declare(strict_types=1);
/** CORE vocabulary semantics for Investment and capital relationships. */
final class RelationshipManager {
 public const PACKAGE='investment_capital_relationships_core_ecosystem';
 public const DOMAIN='Investment and capital relationships';
 public const PREDICATES=[
        'invests_in',
        'investor_of',
        'funded_by',
        'manages_fund_for',
 ];
 public function describe(string $p):array {
  $p=strtolower(trim($p));
  if(!in_array($p,self::PREDICATES,true)) throw new InvalidArgumentException('Predicate outside Investment and capital relationships scope');
  return ['predicate'=>$p,'symmetric'=>false,'requires_evidence'=>true,'temporal'=>true];
 }
}
