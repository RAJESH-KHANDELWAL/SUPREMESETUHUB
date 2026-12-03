<?php
/** API facade for individual wallet finance. */
final class IndividualModuleApiManager
{
    public const MODULE_ID = 'individual_wallet_finance';

    public function describe(): array
    {
        return ['module_id' => self::MODULE_ID, 'status' => 'scaffold'];
    }
}
