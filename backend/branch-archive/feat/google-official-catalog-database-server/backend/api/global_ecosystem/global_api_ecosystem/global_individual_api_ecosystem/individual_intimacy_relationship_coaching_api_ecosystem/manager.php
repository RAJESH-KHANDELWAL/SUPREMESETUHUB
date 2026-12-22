<?php
/** API facade for individual intimacy relationship coaching. */
final class IndividualModuleApiManager
{
    public const MODULE_ID = 'individual_intimacy_relationship_coaching';

    public function describe(): array
    {
        return ['module_id' => self::MODULE_ID, 'status' => 'scaffold'];
    }
}
