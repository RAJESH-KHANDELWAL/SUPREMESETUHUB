<?php
/** CORE facade for individual sexual wellness education. */
final class IndividualCoreManager
{
    public const MODULE_ID = 'individual_sexual_wellness_education';

    public function describe(): array
    {
        return ['module_id' => self::MODULE_ID, 'status' => 'scaffold'];
    }
}
