<?php
/** Individual Relationships API service folder manager. */
declare(strict_types=1);

final class IndividualRelationshipsAPIServiceManager
{
    public const ECOSYSTEM_ID = 'GLOBAL-INDIVIDUAL-RELATIONSHIPS-API-ECOSYSTEM';
    public const COMPONENT = 'service';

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
