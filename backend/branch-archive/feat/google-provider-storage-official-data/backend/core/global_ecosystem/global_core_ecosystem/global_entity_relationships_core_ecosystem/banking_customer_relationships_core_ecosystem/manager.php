<?php
declare(strict_types=1);
/** CORE vocabulary semantics for Banking customer and institution. */
final class RelationshipManager {
 public const PACKAGE='banking_customer_relationships_core_ecosystem';
 public const DOMAIN='Banking customer and institution';
 public const PREDICATES=[
        'customer_of',
        'account_holder_at',
        'authorized_signatory_for',
        'joint_account_holder_with',
 ];
 public function describe(string $p):array {
  $p=strtolower(trim($p));
  if(!in_array($p,self::PREDICATES,true)) throw new InvalidArgumentException('Predicate outside Banking customer and institution scope');
  return ['predicate'=>$p,'symmetric'=>false,'requires_evidence'=>true,'temporal'=>true];
 }
}
