<?php
/**
 * Official Adobe Experience Platform API reference snapshot.
 * Source: https://developer.adobe.com/experience-platform-apis/
 * Wider Adobe APIs, Events, Plugins and SDKs are discoverable in Developer Console.
 */
final class AdobeExperiencePlatformApiCatalog
{
    public const SOURCE_URL = 'https://developer.adobe.com/experience-platform-apis/';
    public const DEVELOPER_CONSOLE_URL = 'https://developer.adobe.com/developer-console/docs/guides/apis-and-services';
    public const CATALOGUE_SNAPSHOT_DATE = '2026-11-30';
    public const API_NAMES = [
        "Access Control API",
        "Audit Query API",
        "Batch Ingestion API",
        "Catalog Service API",
        "Data Access API",
        "Data Distiller Authorization API",
        "Data Hygiene API",
        "Data Prep API",
        "Dataset Service API",
        "Destination Authoring API (Destination SDK)",
        "Flow Service API - Sources",
        "Flow Service API - Destinations",
        "Identity Service API",
        "MTLS Service API",
        "Observability Insights API",
        "Policy Service API",
        "Privacy Service API",
        "Query Service API",
        "Reactor API",
        "Real-time Customer Profile API",
        "Sandbox API",
        "Schema Registry API",
        "Segmentation Service API",
        "Sensei Machine Learning API",
        "Streaming Ingestion API",
        "Unified Tags API",
    ];

    public static function getCatalog(): array
    {
        return array_map(
            static fn(string $name): array => [
                'name' => $name,
                'vendor' => 'Adobe',
                'product_family' => 'Adobe Experience Platform',
                'source_url' => self::SOURCE_URL,
                'api_status' => 'OFFICIAL_REFERENCE_LISTED',
                'live_connection_verified' => false,
                'authentication_configured' => false,
            ],
            self::API_NAMES
        );
    }
}
