<?php
declare(strict_types=1);
/** API validator for Legal client and counsel; does not verify identity or persist claims. */
final class RelationshipManager {
 public const PACKAGE='legal_client_counsel_relationships_api_ecosystem';
 public const DOMAIN='Legal client and counsel';
 public const ALLOWED_PREDICATES=[
        'client_of',
        'represents',
        'counsels',
        'retained_by',
 ];
 public function validate(array $v):array {
  $s=trim((string)($v['subject_id']??'')); $p=strtolower(trim((string)($v['predicate']??'')));
  $o=trim((string)($v['object_id']??'')); $src=trim((string)($v['source']??'user_asserted'))?:'user_asserted';
  if($s===''||$o==='') throw new InvalidArgumentException('subject_id and object_id are required');
  if(!in_array($p,self::ALLOWED_PREDICATES,true)) throw new InvalidArgumentException('Predicate outside Legal client and counsel scope');
  if($s===$o) throw new InvalidArgumentException('Self-relationship edges are not accepted');
  return ['subject_id'=>$s,'predicate'=>$p,'object_id'=>$o,'source'=>$src];
 }
}
