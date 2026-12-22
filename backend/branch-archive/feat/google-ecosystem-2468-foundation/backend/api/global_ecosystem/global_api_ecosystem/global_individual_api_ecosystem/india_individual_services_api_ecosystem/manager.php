<?php
/** API facade for india individual services. */
final class IndividualModuleApiManager
{
    public const MODULE_ID = 'india_individual_services';

    public function describe(): array
    {
        return ['module_id' => self::MODULE_ID, 'status' => 'scaffold'];
    }
}
