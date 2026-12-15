<?php
/** API facade for individual adult subscription membership. */
final class IndividualModuleApiManager
{
    public const MODULE_ID = 'individual_adult_subscription_membership';

    public function describe(): array
    {
        return ['module_id' => self::MODULE_ID, 'status' => 'scaffold'];
    }
}
