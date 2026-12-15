<?php
declare(strict_types=1);
/** CORE vocabulary semantics for Volunteer and organization. */
final class RelationshipManager {
 public const PACKAGE='volunteer_organization_relationships_core_ecosystem';
 public const DOMAIN='Volunteer and organization';
 public const PREDICATES=[
        'volunteers_for',
        'coordinates_volunteer',
        'member_of_volunteer_team',
        'supervises_volunteer',
 ];
 public function describe(string $p):array {
  $p=strtolower(trim($p));
  if(!in_array($p,self::PREDICATES,true)) throw new InvalidArgumentException('Predicate outside Volunteer and organization scope');
  return ['predicate'=>$p,'symmetric'=>false,'requires_evidence'=>true,'temporal'=>true];
 }
}
