<?php
/** API facade for individual sexual wellness education. */
final class IndividualModuleApiManager
{
    public const MODULE_ID = 'individual_sexual_wellness_education';

    public function describe(): array
    {
        return ['module_id' => self::MODULE_ID, 'status' => 'scaffold'];
    }
}
