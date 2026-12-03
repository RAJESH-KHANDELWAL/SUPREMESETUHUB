<?php
/** API facade for individual cloud storage. */
final class IndividualModuleApiManager
{
    public const MODULE_ID = 'individual_cloud_storage';

    public function describe(): array
    {
        return ['module_id' => self::MODULE_ID, 'status' => 'scaffold'];
    }
}
