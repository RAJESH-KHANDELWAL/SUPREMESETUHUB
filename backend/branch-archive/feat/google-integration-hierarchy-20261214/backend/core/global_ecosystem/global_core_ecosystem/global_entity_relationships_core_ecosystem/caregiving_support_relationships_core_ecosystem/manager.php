<?php
declare(strict_types=1);
/** CORE vocabulary and conservative semantics for Caregiving and support. */
final class RelationshipManager
{
    public const PACKAGE = 'caregiving_support_relationships_core_ecosystem';
    public const DOMAIN = 'Caregiving and support';
    public const PREDICATES = [
        'cares_for',
        'receives_care_from',
        'supports',
        'caregiving_authorized_by',
    ];

    public function describe(string $predicate): array
    {
        $predicate = strtolower(trim($predicate));
        if (!in_array($predicate, self::PREDICATES, true)) {
            throw new InvalidArgumentException('Predicate is outside the Caregiving and support scope');
        }
        $symmetric = in_array($predicate, ['sibling_of','friend_of','close_friend_of','neighbor_of','co_resident_with'], true);
        return ['predicate'=>$predicate, 'symmetric'=>$symmetric, 'requires_evidence'=>true, 'temporal'=>true];
    }
}
