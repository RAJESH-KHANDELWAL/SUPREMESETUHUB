<?php
/** CORE facade for individual cloud storage. */
final class IndividualCoreManager
{
    public const MODULE_ID = 'individual_cloud_storage';

    public function describe(): array
    {
        return ['module_id' => self::MODULE_ID, 'status' => 'scaffold'];
    }
}
