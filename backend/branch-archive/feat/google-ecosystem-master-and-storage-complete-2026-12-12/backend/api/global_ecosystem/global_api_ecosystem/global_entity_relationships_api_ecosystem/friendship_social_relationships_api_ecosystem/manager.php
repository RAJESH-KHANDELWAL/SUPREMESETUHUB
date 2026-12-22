<?php
declare(strict_types=1);
/** API contract for Friendship and social ties; does not verify identity or persist claims. */
final class RelationshipManager
{
    public const PACKAGE = 'friendship_social_relationships_api_ecosystem';
    public const DOMAIN = 'Friendship and social ties';
    public const ALLOWED_PREDICATES = [
        'friend_of',
        'close_friend_of',
        'social_contact_of',
        'introduced_by',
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
            throw new InvalidArgumentException('Predicate is outside the Friendship and social ties scope');
        }
        if ($subject === $object) {
            throw new InvalidArgumentException('Self-relationship edges are not accepted');
        }
        return ['subject_id'=>$subject, 'predicate'=>$predicate, 'object_id'=>$object, 'source'=>$source];
    }
}
