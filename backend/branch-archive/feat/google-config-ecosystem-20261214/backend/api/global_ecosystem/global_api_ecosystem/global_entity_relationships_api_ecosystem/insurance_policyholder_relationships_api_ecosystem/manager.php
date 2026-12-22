<?php
declare(strict_types=1);
/** API validator for Insurance policyholder and insurer; does not verify identity or persist claims. */
final class RelationshipManager {
 public const PACKAGE='insurance_policyholder_relationships_api_ecosystem';
 public const DOMAIN='Insurance policyholder and insurer';
 public const ALLOWED_PREDICATES=[
        'policyholder_of',
        'insures',
        'beneficiary_of',
        'claims_against',
 ];
 public function validate(array $v):array {
  $s=trim((string)($v['subject_id']??'')); $p=strtolower(trim((string)($v['predicate']??'')));
  $o=trim((string)($v['object_id']??'')); $src=trim((string)($v['source']??'user_asserted'))?:'user_asserted';
  if($s===''||$o==='') throw new InvalidArgumentException('subject_id and object_id are required');
  if(!in_array($p,self::ALLOWED_PREDICATES,true)) throw new InvalidArgumentException('Predicate outside Insurance policyholder and insurer scope');
  if($s===$o) throw new InvalidArgumentException('Self-relationship edges are not accepted');
  return ['subject_id'=>$s,'predicate'=>$p,'object_id'=>$o,'source'=>$src];
 }
}
