<?php
declare(strict_types=1);
/** CORE vocabulary and conservative semantics for Employment and workplace ties. */
final class RelationshipManager
{
    public const PACKAGE = 'employment_workplace_relationships_core_ecosystem';
    public const DOMAIN = 'Employment and workplace ties';
    public const PREDICATES = [
        'employs',
        'employed_by',
        'reports_to',
        'colleague_of',
    ];

    public function describe(string $predicate): array
    {
        $predicate = strtolower(trim($predicate));
        if (!in_array($predicate, self::PREDICATES, true)) {
            throw new InvalidArgumentException('Predicate is outside the Employment and workplace ties scope');
        }
        $symmetric = in_array($predicate, ['sibling_of','friend_of','close_friend_of','neighbor_of','co_resident_with'], true);
        return ['predicate'=>$predicate, 'symmetric'=>$symmetric, 'requires_evidence'=>true, 'temporal'=>true];
    }
}
