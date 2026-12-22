<?php
declare(strict_types=1);
/** CORE vocabulary and conservative semantics for Adoption and guardianship. */
final class RelationshipManager
{
    public const PACKAGE = 'adoption_guardianship_relationships_core_ecosystem';
    public const DOMAIN = 'Adoption and guardianship';
    public const PREDICATES = [
        'adopts',
        'has_guardian',
        'legal_parent',
        'guardian_of',
    ];

    public function describe(string $predicate): array
    {
        $predicate = strtolower(trim($predicate));
        if (!in_array($predicate, self::PREDICATES, true)) {
            throw new InvalidArgumentException('Predicate is outside the Adoption and guardianship scope');
        }
        $symmetric = in_array($predicate, ['sibling_of','friend_of','close_friend_of','neighbor_of','co_resident_with'], true);
        return ['predicate'=>$predicate, 'symmetric'=>$symmetric, 'requires_evidence'=>true, 'temporal'=>true];
    }
}
