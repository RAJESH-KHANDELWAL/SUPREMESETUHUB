<?php
/** Personal Relationships CORE model folder manager. */
declare(strict_types=1);

final class PersonalRelationshipsCOREModelManager
{
    public const ECOSYSTEM_ID = 'GLOBAL-PERSONAL-RELATIONSHIPS-CORE-ECOSYSTEM';
    public const COMPONENT = 'model';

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
