<?php
declare(strict_types=1);
/** CORE vocabulary and conservative semantics for Recruitment and candidate relationships. */
final class RelationshipManager
{
    public const PACKAGE = 'recruitment_candidate_relationships_core_ecosystem';
    public const DOMAIN = 'Recruitment and candidate relationships';
    public const PREDICATES = [
        'recruits',
        'candidate_of',
        'referred_candidate_to',
        'interviewed_by',
    ];

    public function describe(string $predicate): array
    {
        $predicate = strtolower(trim($predicate));
        if (!in_array($predicate, self::PREDICATES, true)) {
            throw new InvalidArgumentException('Predicate is outside the Recruitment and candidate relationships scope');
        }
        $symmetric = in_array($predicate, ['sibling_of','friend_of','close_friend_of','neighbor_of','co_resident_with'], true);
        return ['predicate'=>$predicate, 'symmetric'=>$symmetric, 'requires_evidence'=>true, 'temporal'=>true];
    }
}
