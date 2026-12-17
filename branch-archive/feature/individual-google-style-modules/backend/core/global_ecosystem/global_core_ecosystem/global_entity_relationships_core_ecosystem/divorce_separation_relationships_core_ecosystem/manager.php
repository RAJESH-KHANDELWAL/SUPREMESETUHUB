<?php
declare(strict_types=1);
/** CORE vocabulary and conservative semantics for Divorce and separation. */
final class RelationshipManager
{
    public const PACKAGE = 'divorce_separation_relationships_core_ecosystem';
    public const DOMAIN = 'Divorce and separation';
    public const PREDICATES = [
        'divorced_from',
        'legally_separated_from',
        'former_spouse_of',
        'co_parent_with',
    ];

    public function describe(string $predicate): array
    {
        $predicate = strtolower(trim($predicate));
        if (!in_array($predicate, self::PREDICATES, true)) {
            throw new InvalidArgumentException('Predicate is outside the Divorce and separation scope');
        }
        $symmetric = in_array($predicate, ['sibling_of','friend_of','close_friend_of','neighbor_of','co_resident_with'], true);
        return ['predicate'=>$predicate, 'symmetric'=>$symmetric, 'requires_evidence'=>true, 'temporal'=>true];
    }
}
