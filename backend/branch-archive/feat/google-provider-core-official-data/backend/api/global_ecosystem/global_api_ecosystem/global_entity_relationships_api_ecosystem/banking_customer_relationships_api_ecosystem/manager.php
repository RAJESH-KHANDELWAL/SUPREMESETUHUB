<?php
declare(strict_types=1);
/** API validator for Banking customer and institution; does not verify identity or persist claims. */
final class RelationshipManager {
 public const PACKAGE='banking_customer_relationships_api_ecosystem';
 public const DOMAIN='Banking customer and institution';
 public const ALLOWED_PREDICATES=[
        'customer_of',
        'account_holder_at',
        'authorized_signatory_for',
        'joint_account_holder_with',
 ];
 public function validate(array $v):array {
  $s=trim((string)($v['subject_id']??'')); $p=strtolower(trim((string)($v['predicate']??'')));
  $o=trim((string)($v['object_id']??'')); $src=trim((string)($v['source']??'user_asserted'))?:'user_asserted';
  if($s===''||$o==='') throw new InvalidArgumentException('subject_id and object_id are required');
  if(!in_array($p,self::ALLOWED_PREDICATES,true)) throw new InvalidArgumentException('Predicate outside Banking customer and institution scope');
  if($s===$o) throw new InvalidArgumentException('Self-relationship edges are not accepted');
  return ['subject_id'=>$s,'predicate'=>$p,'object_id'=>$o,'source'=>$src];
 }
}
