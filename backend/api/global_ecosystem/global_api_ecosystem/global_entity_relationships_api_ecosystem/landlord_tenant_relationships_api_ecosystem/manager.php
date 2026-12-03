<?php
declare(strict_types=1);
/** API contract for Landlord and tenant relationships; does not verify identity or persist claims. */
final class RelationshipManager
{
    public const PACKAGE = 'landlord_tenant_relationships_api_ecosystem';
    public const DOMAIN = 'Landlord and tenant relationships';
    public const ALLOWED_PREDICATES = [
        'landlord_of',
        'tenant_of',
        'leases_property_to',
        'rents_property_from',
    ];

    public function validate(array $value): array
    {
        $subject = trim((string)($value['subject_id'] ?? ''));
        $predicate = strtolower(trim((string)($value['predicate'] ?? '')));
        $object = trim((string)($value['object_id'] ?? ''));
        $source = trim((string)($value['source'] ?? 'user_asserted')) ?: 'user_asserted';
        if ($subject === '' || $object === '') {
            throw new InvalidArgumentException('subject_id and object_id are required');
        }
        if (!in_array($predicate, self::ALLOWED_PREDICATES, true)) {
            throw new InvalidArgumentException('Predicate is outside the Landlord and tenant relationships scope');
        }
        if ($subject === $object) {
            throw new InvalidArgumentException('Self-relationship edges are not accepted');
        }
        return ['subject_id'=>$subject, 'predicate'=>$predicate, 'object_id'=>$object, 'source'=>$source];
    }
}
