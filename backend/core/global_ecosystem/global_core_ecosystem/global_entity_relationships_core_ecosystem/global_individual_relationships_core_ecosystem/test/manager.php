<?php
/** Individual Relationships CORE test folder manager. */
declare(strict_types=1);

final class IndividualRelationshipsCORETestManager
{
    public const ECOSYSTEM_ID = 'GLOBAL-INDIVIDUAL-RELATIONSHIPS-CORE-ECOSYSTEM';
    public const COMPONENT = 'test';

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
