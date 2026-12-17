<?php
/** API facade for individual education learning. */
final class IndividualModuleApiManager
{
    public const MODULE_ID = 'individual_education_learning';

    public function describe(): array
    {
        return ['module_id' => self::MODULE_ID, 'status' => 'scaffold'];
    }
}
