<?php
declare(strict_types=1);

/** Canonical models package facade for the CORE category. */
final class ModelsManager
{
    public static function status(): array
    {
        return [
            'success' => true,
            'component' => 'models',
            'ecosystem_type' => 'CORE',
            'compatibility_module' => 'model',
        ];
    }
}
