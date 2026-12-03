<?php
/** API facade for individual adult age verification. */
final class IndividualModuleApiManager
{
    public const MODULE_ID = 'individual_adult_age_verification';

    public function describe(): array
    {
        return ['module_id' => self::MODULE_ID, 'status' => 'scaffold'];
    }
}
