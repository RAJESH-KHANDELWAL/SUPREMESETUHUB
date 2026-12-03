<?php
/** API facade for individual adult performer rights consent. */
final class IndividualModuleApiManager
{
    public const MODULE_ID = 'individual_adult_performer_rights_consent';

    public function describe(): array
    {
        return ['module_id' => self::MODULE_ID, 'status' => 'scaffold'];
    }
}
