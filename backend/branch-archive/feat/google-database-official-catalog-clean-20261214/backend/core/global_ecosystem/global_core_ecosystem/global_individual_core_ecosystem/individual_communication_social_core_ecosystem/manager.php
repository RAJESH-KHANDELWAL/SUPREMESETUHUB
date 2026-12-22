<?php
/** CORE facade for individual communication social. */
final class IndividualCoreManager
{
    public const MODULE_ID = 'individual_communication_social';

    public function describe(): array
    {
        return ['module_id' => self::MODULE_ID, 'status' => 'scaffold'];
    }
}
