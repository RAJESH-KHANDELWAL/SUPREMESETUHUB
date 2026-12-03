<?php
/** API facade for individual adult payments payouts. */
final class IndividualModuleApiManager
{
    public const MODULE_ID = 'individual_adult_payments_payouts';

    public function describe(): array
    {
        return ['module_id' => self::MODULE_ID, 'status' => 'scaffold'];
    }
}
