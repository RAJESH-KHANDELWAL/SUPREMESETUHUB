<?php
declare(strict_types=1);
/** CORE vocabulary and conservative semantics for Ancestry and genealogy. */
final class RelationshipManager
{
    public const PACKAGE = 'ancestry_genealogy_relationships_core_ecosystem';
    public const DOMAIN = 'Ancestry and genealogy';
    public const PREDICATES = [
        'ancestor_of',
        'descendant_of',
        'lineage_of',
        'genealogically_related_to',
    ];

    public function describe(string $predicate): array
    {
        $predicate = strtolower(trim($predicate));
        if (!in_array($predicate, self::PREDICATES, true)) {
            throw new InvalidArgumentException('Predicate is outside the Ancestry and genealogy scope');
        }
        $symmetric = in_array($predicate, ['sibling_of','friend_of','close_friend_of','neighbor_of','co_resident_with'], true);
        return ['predicate'=>$predicate, 'symmetric'=>$symmetric, 'requires_evidence'=>true, 'temporal'=>true];
    }
}
