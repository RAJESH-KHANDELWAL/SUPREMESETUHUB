<?php
declare(strict_types=1);
/** CORE vocabulary and conservative semantics for Neighbor and residential ties. */
final class RelationshipManager
{
    public const PACKAGE = 'neighbor_resident_relationships_core_ecosystem';
    public const DOMAIN = 'Neighbor and residential ties';
    public const PREDICATES = [
        'neighbor_of',
        'co_resident_with',
        'former_neighbor_of',
        'resident_in',
    ];

    public function describe(string $predicate): array
    {
        $predicate = strtolower(trim($predicate));
        if (!in_array($predicate, self::PREDICATES, true)) {
            throw new InvalidArgumentException('Predicate is outside the Neighbor and residential ties scope');
        }
        $symmetric = in_array($predicate, ['sibling_of','friend_of','close_friend_of','neighbor_of','co_resident_with'], true);
        return ['predicate'=>$predicate, 'symmetric'=>$symmetric, 'requires_evidence'=>true, 'temporal'=>true];
    }
}
