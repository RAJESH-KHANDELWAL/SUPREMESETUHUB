<?php
declare(strict_types=1);

/** Canonical events package facade for the CORE category. */
final class EventsManager
{
    public static function status(): array
    {
        return [
            'success' => true,
            'component' => 'events',
            'ecosystem_type' => 'CORE',
            'compatibility_module' => 'event',
        ];
    }
}
