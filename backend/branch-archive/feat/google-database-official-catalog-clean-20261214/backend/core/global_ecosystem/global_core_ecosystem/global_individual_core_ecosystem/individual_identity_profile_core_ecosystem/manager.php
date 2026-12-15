<?php
/** CORE facade for individual identity profile. */
final class IndividualCoreManager
{
    public const MODULE_ID = 'individual_identity_profile';

    public function describe(): array
    {
        return ['module_id' => self::MODULE_ID, 'status' => 'scaffold'];
    }
}
