<?php
/** API facade for individual service tiers normal to supreme. */
final class IndividualModuleApiManager
{
    public const MODULE_ID = 'individual_service_tiers_normal_to_supreme';

    public function describe(): array
    {
        return ['module_id' => self::MODULE_ID, 'status' => 'scaffold'];
    }
}
