<?php
/** CORE facade for individual account access. */
final class IndividualCoreManager
{
    public const MODULE_ID = 'individual_account_access';

    public function describe(): array
    {
        return ['module_id' => self::MODULE_ID, 'status' => 'scaffold'];
    }
}
