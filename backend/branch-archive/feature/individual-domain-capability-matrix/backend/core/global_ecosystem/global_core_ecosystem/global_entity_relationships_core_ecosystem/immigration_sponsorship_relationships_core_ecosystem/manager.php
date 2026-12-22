<?php
declare(strict_types=1);
/** CORE vocabulary semantics for Immigration sponsor and applicant. */
final class RelationshipManager {
 public const PACKAGE='immigration_sponsorship_relationships_core_ecosystem';
 public const DOMAIN='Immigration sponsor and applicant';
 public const PREDICATES=[
        'sponsors_immigration_of',
        'applicant_for',
        'dependent_of_sponsor',
        'petitioned_by',
 ];
 public function describe(string $p):array {
  $p=strtolower(trim($p));
  if(!in_array($p,self::PREDICATES,true)) throw new InvalidArgumentException('Predicate outside Immigration sponsor and applicant scope');
  return ['predicate'=>$p,'symmetric'=>false,'requires_evidence'=>true,'temporal'=>true];
 }
}
