<?php
/**
 * Read-only manager for the provider-level Google ecosystem.
 *
 * Status mirrors the Python manager's public contract. This PHP manager does
 * not fetch remote catalogs or claim live Google API connectivity.
 */
declare(strict_types=1);

final class GoogleEcosystemManager
{
    public const NAME = 'GOOGLE ECOSYSTEM';
    public const PROVIDER = 'Google';
    public const ROOT_PATH = 'backend/global_ecosystem/google_ecosystem';

    /** @return array<string, mixed> */
    public function productScope(string $slug): array
    {
        $groups = json_decode(file_get_contents(__DIR__ . '/namespace_classification.json'), true, 512, JSON_THROW_ON_ERROR);
        if (!in_array($slug, $groups['products'], true)) {
            throw new InvalidArgumentException('Unknown Google product namespace');
        }
        $scope = json_decode(file_get_contents(__DIR__ . '/' . $slug . '/catalog_scope.json'), true, 512, JSON_THROW_ON_ERROR);
        if (($scope['slug'] ?? null) !== $slug) {
            throw new RuntimeException('Product scope mismatch');
        }
        return $scope;
    }

    public function layerCoverage(): array
    {
        $groups = json_decode(file_get_contents(__DIR__ . '/namespace_classification.json'), true, 512, JSON_THROW_ON_ERROR);
        $result = [];
        foreach ($groups['technical_layers'] as $name) {
            $result[strtoupper(substr($name, 7, -10))] = [];
        }
        foreach ($groups['products'] as $slug) {
            foreach ($this->productScope($slug)['layer_evidence'] as $layer => $evidence) {
                $result[$layer][] = $slug;
            }
        }
        return $result;
    }

    public function status(): array
    {
        $catalogs = [
            [
                'source_id' => 'consumer_products',
                'title' => 'Google products and services',
                'url' => 'https://about.google/products/',
                'count_semantics' => 'unique displayed product names in the checked-in directory snapshot',
                'status' => 'SNAPSHOT_REQUIRES_REFRESH',
            ],
            [
                'source_id' => 'google_cloud_quick_reference',
                'title' => 'Google Cloud products at a glance',
                'url' => 'https://docs.cloud.google.com/docs/product-list',
                'count_semantics' => 'entries in the checked-in quick-reference snapshot; not the complete commercial catalog',
                'status' => 'SNAPSHOT_REQUIRES_REFRESH',
            ],
            [
                'source_id' => 'google_cloud_products',
                'title' => 'Google Cloud products and services',
                'url' => 'https://cloud.google.com/products',
                'count_semantics' => 'Google currently advertises 150+ products; marketing headline, not an exact itemized count',
                'status' => 'OFFICIAL_LIVE_DIRECTORY',
            ],
            [
                'source_id' => 'developer_products',
                'title' => 'Google for Developers products',
                'url' => 'https://developers.google.com/products',
                'count_semantics' => 'official developer product directory; category pages may overlap other catalogs',
                'status' => 'OFFICIAL_LIVE_DIRECTORY',
            ],
            [
                'source_id' => 'workspace_developer_products',
                'title' => 'Google Workspace developer products',
                'url' => 'https://developers.google.com/workspace/products',
                'count_semantics' => 'Workspace developer platforms, extensions, apps and APIs; not all are separate end-user products',
                'status' => 'OFFICIAL_LIVE_DIRECTORY',
            ],
            [
                'source_id' => 'google_api_discovery',
                'title' => 'Google API Discovery Service',
                'url' => 'https://discovery.googleapis.com/discovery/v1/apis',
                'count_semantics' => 'API/version directory entries; one API can have multiple versions',
                'status' => 'DYNAMIC_OFFICIAL_ENDPOINT_NOT_SNAPSHOTTED',
            ],
        ];

        $classification = json_decode(file_get_contents(__DIR__ . '/namespace_classification.json'), true, 512, JSON_THROW_ON_ERROR);
        $productNamespaces = $classification['products'];
        $governance = [];
        foreach ($classification['governance'] as $name) {
            $governance[$name] = json_decode(file_get_contents(__DIR__ . '/' . $name . '/official_sources.json'), true, 512, JSON_THROW_ON_ERROR);
        }

        return [
            'success' => true,
            'provider' => self::PROVIDER,
            'ecosystem' => self::NAME,
            'root_path' => self::ROOT_PATH,
            'existing_product_namespace_count' => count($productNamespaces),
            'technical_layer_count' => count($classification['technical_layers']),
            'governance_ecosystem_count' => count($classification['governance']),
            'governance' => $governance,
            'official_source_count' => count($catalogs),
            'official_global_total' => null,
            'catalogs' => $catalogs,
            'official_source_sync_available' => true,
            'official_source_sync_module' => 'official_source_sync.py',
            'live_google_api_discovery_fetched' => false,
            'live_google_product_catalog_fetched' => false,
        ];
    }
}
