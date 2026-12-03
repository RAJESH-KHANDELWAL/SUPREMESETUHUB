<?php
/** Personal Relationships API event folder manager. */
declare(strict_types=1);

final class PersonalRelationshipsAPIEventManager
{
    public const ECOSYSTEM_ID = 'GLOBAL-PERSONAL-RELATIONSHIPS-API-ECOSYSTEM';
    public const COMPONENT = 'event';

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
