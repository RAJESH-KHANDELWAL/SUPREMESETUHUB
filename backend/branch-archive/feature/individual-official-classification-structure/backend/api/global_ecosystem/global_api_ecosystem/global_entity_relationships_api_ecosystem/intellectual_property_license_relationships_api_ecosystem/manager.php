<?php
declare(strict_types=1);
/** API validator for Intellectual property licensing; does not verify identity or persist claims. */
final class RelationshipManager {
 public const PACKAGE='intellectual_property_license_relationships_api_ecosystem';
 public const DOMAIN='Intellectual property licensing';
 public const ALLOWED_PREDICATES=[
        'owns_ip_rights_in',
        'licenses_ip_to',
        'licensee_of',
        'authorized_distributor_for',
 ];
 public function validate(array $v):array {
  $s=trim((string)($v['subject_id']??'')); $p=strtolower(trim((string)($v['predicate']??'')));
  $o=trim((string)($v['object_id']??'')); $src=trim((string)($v['source']??'user_asserted'))?:'user_asserted';
  if($s===''||$o==='') throw new InvalidArgumentException('subject_id and object_id are required');
  if(!in_array($p,self::ALLOWED_PREDICATES,true)) throw new InvalidArgumentException('Predicate outside Intellectual property licensing scope');
  if($s===$o) throw new InvalidArgumentException('Self-relationship edges are not accepted');
  return ['subject_id'=>$s,'predicate'=>$p,'object_id'=>$o,'source'=>$src];
 }
}
