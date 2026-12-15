<?php
declare(strict_types=1);
/** CORE vocabulary and conservative semantics for Friendship and social ties. */
final class RelationshipManager
{
    public const PACKAGE = 'friendship_social_relationships_core_ecosystem';
    public const DOMAIN = 'Friendship and social ties';
    public const PREDICATES = [
        'friend_of',
        'close_friend_of',
        'social_contact_of',
        'introduced_by',
    ];

    public function describe(string $predicate): array
    {
        $predicate = strtolower(trim($predicate));
        if (!in_array($predicate, self::PREDICATES, true)) {
            throw new InvalidArgumentException('Predicate is outside the Friendship and social ties scope');
        }
        $symmetric = in_array($predicate, ['sibling_of','friend_of','close_friend_of','neighbor_of','co_resident_with'], true);
        return ['predicate'=>$predicate, 'symmetric'=>$symmetric, 'requires_evidence'=>true, 'temporal'=>true];
    }
}
