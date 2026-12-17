<?php
declare(strict_types=1);
/** CORE vocabulary semantics for Nonprofit donor and beneficiary. */
final class RelationshipManager {
 public const PACKAGE='nonprofit_donor_beneficiary_relationships_core_ecosystem';
 public const DOMAIN='Nonprofit donor and beneficiary';
 public const PREDICATES=[
        'donates_to',
        'beneficiary_of',
        'sponsors_program_for',
        'grant_recipient_of',
 ];
 public function describe(string $p):array {
  $p=strtolower(trim($p));
  if(!in_array($p,self::PREDICATES,true)) throw new InvalidArgumentException('Predicate outside Nonprofit donor and beneficiary scope');
  return ['predicate'=>$p,'symmetric'=>false,'requires_evidence'=>true,'temporal'=>true];
 }
}
