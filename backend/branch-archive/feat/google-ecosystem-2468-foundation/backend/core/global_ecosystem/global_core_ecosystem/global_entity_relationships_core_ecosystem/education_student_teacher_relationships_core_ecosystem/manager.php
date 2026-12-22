<?php
declare(strict_types=1);
/** CORE vocabulary semantics for Education student and teacher. */
final class RelationshipManager {
 public const PACKAGE='education_student_teacher_relationships_core_ecosystem';
 public const DOMAIN='Education student and teacher';
 public const PREDICATES=[
        'student_of',
        'teaches',
        'enrolled_at',
        'mentored_by',
 ];
 public function describe(string $p):array {
  $p=strtolower(trim($p));
  if(!in_array($p,self::PREDICATES,true)) throw new InvalidArgumentException('Predicate outside Education student and teacher scope');
  return ['predicate'=>$p,'symmetric'=>false,'requires_evidence'=>true,'temporal'=>true];
 }
}
