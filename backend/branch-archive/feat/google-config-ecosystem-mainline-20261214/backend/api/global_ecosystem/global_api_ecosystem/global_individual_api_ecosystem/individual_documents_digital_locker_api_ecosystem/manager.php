<?php
/** API facade for individual documents digital locker. */
final class IndividualModuleApiManager
{
    public const MODULE_ID = 'individual_documents_digital_locker';

    public function describe(): array
    {
        return ['module_id' => self::MODULE_ID, 'status' => 'scaffold'];
    }
}
