<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/global_bada_business_core_ecosystem/manager.php';

abstract class BadaBusinessRegistryCourse
{
    abstract public static function getLinkId(): string;

    public static function getCourseId(): ?int
    {
        return bada_business_core_get_link(static::getLinkId())['course_id'] ?? null;
    }

    public static function getCourseUrl(): ?string
    {
        return bada_business_core_get_link(static::getLinkId())['url'] ?? null;
    }

    public static function status(): array
    {
        $record = bada_business_core_get_link(static::getLinkId());
        return [
            'success' => $record !== null,
            'link_id' => static::getLinkId(),
            'course_id' => $record['course_id'] ?? null,
            'course_url' => $record['url'] ?? null,
            'available_in_registry' => $record !== null,
            'catalogue' => 'BADA_BUSINESS_LINK_REGISTRY',
            'mode' => 'READ_ONLY',
        ];
    }
}
