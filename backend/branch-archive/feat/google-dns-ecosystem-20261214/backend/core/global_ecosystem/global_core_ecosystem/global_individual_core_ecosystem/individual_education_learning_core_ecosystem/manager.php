<?php
/** CORE facade for individual education learning. */
final class IndividualCoreManager
{
    public const MODULE_ID = 'individual_education_learning';

    public function describe(): array
    {
        return ['module_id' => self::MODULE_ID, 'status' => 'scaffold'];
    }
}
