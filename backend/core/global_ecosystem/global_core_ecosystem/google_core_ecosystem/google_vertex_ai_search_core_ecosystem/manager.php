<?php
/** Product-level Google Core manager; metadata only, no live provider calls. */
final class GoogleProductCoreManager
{
    public const PRODUCT = {
    'provider' => "google",
    'product_id' => "google_vertex_ai_search",
    'product_name' => "Vertex AI Search",
    'category' => "ENTERPRISE_SEARCH_AND_RAG",
    'core_folder' => "google_vertex_ai_search_core_ecosystem",
    'api_folder' => "google_vertex_ai_search_api_ecosystem",
    'registration_status' => "CATALOG_REGISTERED",
    'live_connection_verified' => false
};
    public static function getProduct(): array { return self::PRODUCT; }
    public static function status(): array { return ['success' => true] + self::getProduct(); }
    public static function capabilities(): array { return ['success' => true, 'product_id' => self::PRODUCT['product_id'], 'declared' => [], 'note' => 'Catalog registration does not imply executable capabilities.']; }
}
