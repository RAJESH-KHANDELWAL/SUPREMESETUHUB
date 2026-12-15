<?php
declare(strict_types=1);
/** API contract for Caregiving and support; does not verify identity or persist claims. */
final class RelationshipManager
{
    public const PACKAGE = 'caregiving_support_relationships_api_ecosystem';
    public const DOMAIN = 'Caregiving and support';
    public const ALLOWED_PREDICATES = [
        'cares_for',
        'receives_care_from',
        'supports',
        'caregiving_authorized_by',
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
            throw new InvalidArgumentException('Predicate is outside the Caregiving and support scope');
        }
        if ($subject === $object) {
            throw new InvalidArgumentException('Self-relationship edges are not accepted');
        }
        return ['subject_id'=>$subject, 'predicate'=>$predicate, 'object_id'=>$object, 'source'=>$source];
    }
}
