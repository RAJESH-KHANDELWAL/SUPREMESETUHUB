<?php
declare(strict_types=1);
/** CORE vocabulary and conservative semantics for Sibling and family ties. */
final class RelationshipManager
{
    public const PACKAGE = 'sibling_family_relationships_core_ecosystem';
    public const DOMAIN = 'Sibling and family ties';
    public const PREDICATES = [
        'sibling_of',
        'half_sibling_of',
        'step_sibling_of',
        'foster_sibling_of',
    ];

    public function describe(string $predicate): array
    {
        $predicate = strtolower(trim($predicate));
        if (!in_array($predicate, self::PREDICATES, true)) {
            throw new InvalidArgumentException('Predicate is outside the Sibling and family ties scope');
        }
        $symmetric = in_array($predicate, ['sibling_of','friend_of','close_friend_of','neighbor_of','co_resident_with'], true);
        return ['predicate'=>$predicate, 'symmetric'=>$symmetric, 'requires_evidence'=>true, 'temporal'=>true];
    }
}
