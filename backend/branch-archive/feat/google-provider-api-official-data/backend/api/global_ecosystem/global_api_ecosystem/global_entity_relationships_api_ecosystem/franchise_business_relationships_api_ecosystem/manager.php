<?php
declare(strict_types=1);
/** API validator for Franchise business relationships; does not verify identity or persist claims. */
final class RelationshipManager {
 public const PACKAGE='franchise_business_relationships_api_ecosystem';
 public const DOMAIN='Franchise business relationships';
 public const ALLOWED_PREDICATES=[
        'franchisee_of',
        'franchises_to',
        'master_franchisee_of',
        'territory_operator_for',
 ];
 public function validate(array $v):array {
  $s=trim((string)($v['subject_id']??'')); $p=strtolower(trim((string)($v['predicate']??'')));
  $o=trim((string)($v['object_id']??'')); $src=trim((string)($v['source']??'user_asserted'))?:'user_asserted';
  if($s===''||$o==='') throw new InvalidArgumentException('subject_id and object_id are required');
  if(!in_array($p,self::ALLOWED_PREDICATES,true)) throw new InvalidArgumentException('Predicate outside Franchise business relationships scope');
  if($s===$o) throw new InvalidArgumentException('Self-relationship edges are not accepted');
  return ['subject_id'=>$s,'predicate'=>$p,'object_id'=>$o,'source'=>$src];
 }
}
