<?php
/** API facade for individual identity profile. */
final class IndividualModuleApiManager
{
    public const MODULE_ID = 'individual_identity_profile';

    public function describe(): array
    {
        return ['module_id' => self::MODULE_ID, 'status' => 'scaffold'];
    }
}
