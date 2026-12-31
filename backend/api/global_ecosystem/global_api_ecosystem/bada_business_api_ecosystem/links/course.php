<?php
declare(strict_types=1);

require_once dirname(__DIR__, 5) . '/core/global_ecosystem/global_core_ecosystem/bada_business_core_ecosystem/links/course.php';

abstract class BadaBusinessRegistryAPICourse extends BadaBusinessRegistryCourse
{
    public static function status(): array
    {
        return parent::status() + ['api_status' => 'NOT_VERIFIED', 'api_calls_performed' => 0];
    }
}
