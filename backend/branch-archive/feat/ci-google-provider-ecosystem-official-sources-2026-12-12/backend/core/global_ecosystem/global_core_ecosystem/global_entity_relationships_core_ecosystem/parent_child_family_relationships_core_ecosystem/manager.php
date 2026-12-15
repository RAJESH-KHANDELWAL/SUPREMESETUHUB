<?php
declare(strict_types=1);
/** CORE vocabulary and conservative semantics for Parent and child family. */
final class RelationshipManager
{
    public const PACKAGE = 'parent_child_family_relationships_core_ecosystem';
    public const DOMAIN = 'Parent and child family';
    public const PREDICATES = [
        'parent_of',
        'child_of',
        'legal_parent_of',
        'step_parent_of',
    ];

    public function describe(string $predicate): array
    {
        $predicate = strtolower(trim($predicate));
        if (!in_array($predicate, self::PREDICATES, true)) {
            throw new InvalidArgumentException('Predicate is outside the Parent and child family scope');
        }
        $symmetric = in_array($predicate, ['sibling_of','friend_of','close_friend_of','neighbor_of','co_resident_with'], true);
        return ['predicate'=>$predicate, 'symmetric'=>$symmetric, 'requires_evidence'=>true, 'temporal'=>true];
    }
}
