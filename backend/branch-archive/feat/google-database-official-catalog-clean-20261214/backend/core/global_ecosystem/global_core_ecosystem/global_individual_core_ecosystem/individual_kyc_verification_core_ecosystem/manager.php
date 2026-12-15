<?php
/** CORE facade for individual kyc verification. */
final class IndividualCoreManager
{
    public const MODULE_ID = 'individual_kyc_verification';

    public function describe(): array
    {
        return ['module_id' => self::MODULE_ID, 'status' => 'scaffold'];
    }
}
