<?php
/** API facade for global individual services. */
final class IndividualModuleApiManager
{
    public const MODULE_ID = 'global_individual_services';

    public function describe(): array
    {
        return ['module_id' => self::MODULE_ID, 'status' => 'scaffold'];
    }
}
