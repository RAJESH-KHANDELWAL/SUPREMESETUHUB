<?php
declare(strict_types=1);
/** CORE vocabulary semantics for Intellectual property licensing. */
final class RelationshipManager {
 public const PACKAGE='intellectual_property_license_relationships_core_ecosystem';
 public const DOMAIN='Intellectual property licensing';
 public const PREDICATES=[
        'owns_ip_rights_in',
        'licenses_ip_to',
        'licensee_of',
        'authorized_distributor_for',
 ];
 public function describe(string $p):array {
  $p=strtolower(trim($p));
  if(!in_array($p,self::PREDICATES,true)) throw new InvalidArgumentException('Predicate outside Intellectual property licensing scope');
  return ['predicate'=>$p,'symmetric'=>false,'requires_evidence'=>true,'temporal'=>true];
 }
}
