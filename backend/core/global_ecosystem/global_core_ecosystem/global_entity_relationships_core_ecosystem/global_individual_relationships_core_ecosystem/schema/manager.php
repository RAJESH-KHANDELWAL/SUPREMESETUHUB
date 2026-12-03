<?php
/** Individual Relationships CORE schema folder manager. */
declare(strict_types=1);

final class IndividualRelationshipsCORESchemaManager
{
    public const ECOSYSTEM_ID = 'GLOBAL-INDIVIDUAL-RELATIONSHIPS-CORE-ECOSYSTEM';
    public const COMPONENT = 'schema';

    /** @return array<string, mixed> */
    public function status(): array
    {
        return [
            'success' => true,
            'ecosystem_id' => self::ECOSYSTEM_ID,
            'component' => self::COMPONENT,
            'read_only' => true,
            'write_enabled' => false,
        ];
    }
}
