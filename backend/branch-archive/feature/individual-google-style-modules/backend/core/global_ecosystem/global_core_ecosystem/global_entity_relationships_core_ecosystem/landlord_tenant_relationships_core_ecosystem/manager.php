<?php
declare(strict_types=1);
/** CORE vocabulary and conservative semantics for Landlord and tenant relationships. */
final class RelationshipManager
{
    public const PACKAGE = 'landlord_tenant_relationships_core_ecosystem';
    public const DOMAIN = 'Landlord and tenant relationships';
    public const PREDICATES = [
        'landlord_of',
        'tenant_of',
        'leases_property_to',
        'rents_property_from',
    ];

    public function describe(string $predicate): array
    {
        $predicate = strtolower(trim($predicate));
        if (!in_array($predicate, self::PREDICATES, true)) {
            throw new InvalidArgumentException('Predicate is outside the Landlord and tenant relationships scope');
        }
        $symmetric = in_array($predicate, ['sibling_of','friend_of','close_friend_of','neighbor_of','co_resident_with'], true);
        return ['predicate'=>$predicate, 'symmetric'=>$symmetric, 'requires_evidence'=>true, 'temporal'=>true];
    }
}
