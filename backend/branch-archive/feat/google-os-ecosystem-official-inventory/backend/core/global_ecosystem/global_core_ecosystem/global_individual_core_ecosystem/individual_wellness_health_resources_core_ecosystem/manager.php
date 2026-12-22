<?php
/** CORE facade for individual wellness health resources. */
final class IndividualCoreManager
{
    public const MODULE_ID = 'individual_wellness_health_resources';

    public function describe(): array
    {
        return ['module_id' => self::MODULE_ID, 'status' => 'scaffold'];
    }
}
