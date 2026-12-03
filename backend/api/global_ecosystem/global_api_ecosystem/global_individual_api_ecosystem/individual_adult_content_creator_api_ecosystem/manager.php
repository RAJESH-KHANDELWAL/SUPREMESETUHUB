<?php
/** API facade for individual adult content creator. */
final class IndividualModuleApiManager
{
    public const MODULE_ID = 'individual_adult_content_creator';

    public function describe(): array
    {
        return ['module_id' => self::MODULE_ID, 'status' => 'scaffold'];
    }
}
