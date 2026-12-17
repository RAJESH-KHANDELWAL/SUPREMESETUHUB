<?php
declare(strict_types=1);
/** CORE vocabulary and conservative semantics for Marriage and spousal relationships. */
final class RelationshipManager
{
    public const PACKAGE = 'marriage_spousal_relationships_core_ecosystem';
    public const DOMAIN = 'Marriage and spousal relationships';
    public const PREDICATES = [
        'spouse_of',
        'married_to',
        'separated_from',
        'annulled_marriage_with',
    ];

    public function describe(string $predicate): array
    {
        $predicate = strtolower(trim($predicate));
        if (!in_array($predicate, self::PREDICATES, true)) {
            throw new InvalidArgumentException('Predicate is outside the Marriage and spousal relationships scope');
        }
        $symmetric = in_array($predicate, ['sibling_of','friend_of','close_friend_of','neighbor_of','co_resident_with'], true);
        return ['predicate'=>$predicate, 'symmetric'=>$symmetric, 'requires_evidence'=>true, 'temporal'=>true];
    }
}
