<?php
declare(strict_types=1);

return new class {
    private const FAMILIES = [
        'adobe_acrobat_sign_api_ecosystem',
        'adobe_analytics_api_ecosystem',
        'adobe_commerce_api_ecosystem',
        'adobe_creative_cloud_assets_api_ecosystem',
        'adobe_experience_platform_api_ecosystem',
        'adobe_firefly_services_api_ecosystem',
        'adobe_oauth_identity_ecosystem',
        'adobe_pdf_services_api_ecosystem',
        'adobe_video_frameio_api_ecosystem',
        'adobe_stock_api_ecosystem',
    ];

    private function entitlementMatrix(): array {
        $raw = file_get_contents(__DIR__ . '/entitlement_requirements.json');
        if ($raw === false) {
            throw new RuntimeException('ADOBE_ENTITLEMENT_MATRIX_NOT_READABLE');
        }
        $data = json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
        if (($data['provider'] ?? null) !== 'Adobe' || count($data['families'] ?? []) !== count(self::FAMILIES)) {
            throw new RuntimeException('ADOBE_ENTITLEMENT_MATRIX_INVALID');
        }
        $ids = array_column($data['families'], 'id');
        if (array_diff(self::FAMILIES, $ids) || array_diff($ids, self::FAMILIES)) {
            throw new RuntimeException('ADOBE_ENTITLEMENT_FAMILY_MISMATCH');
        }
        return $data;
    }

    public function listFamilies(): array {
        $matrix = $this->entitlementMatrix();
        $requirements = [];
        foreach ($matrix['families'] as $item) {
            $requirements[$item['id']] = $item;
        }
        $items = [];
        foreach (self::FAMILIES as $name) {
            $raw = file_get_contents(__DIR__ . '/' . $name . '/api_contract.json');
            if ($raw === false) {
                throw new RuntimeException('ADOBE_API_CONTRACT_NOT_READABLE');
            }
            $data = json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
            if (($data['provider'] ?? null) !== 'adobe') {
                throw new RuntimeException('ADOBE_API_CONTRACT_PROVIDER_MISMATCH');
            }
            $catalog = $data['endpoint_catalog'] ?? [];
            if (!is_array($catalog)) {
                throw new RuntimeException('ADOBE_ENDPOINT_CATALOG_MUST_BE_A_LIST');
            }
            if (isset($data['catalog_audit']['endpoint_count']) && $data['catalog_audit']['endpoint_count'] !== count($catalog)) {
                throw new RuntimeException('ADOBE_ENDPOINT_CATALOG_AUDIT_COUNT_MISMATCH');
            }
            $data['folder'] = $name;
            $data['endpoint_catalog_count'] = count($catalog);
            $data['entitlement_requirements'] = $requirements[$name];
            $data['authentication_configured'] = false;
            $data['api_calls_performed'] = 0;
            $items[] = $data;
        }
        return $items;
    }

    public function status(): array {
        $items = $this->listFamilies();
        $count = static fn(string $key): int => count(array_filter($items, static fn(array $item): bool => !empty($item[$key])));
        return [
            'success' => true,
            'provider' => 'Adobe',
            'layer' => 'API',
            'family_count' => count($items),
            'official_references_recorded' => $count('official_documentation_url'),
            'entitlement_requirements_documented' => count(array_filter($items, static fn(array $item): bool => !empty($item['entitlement_requirements']['access_gate']))),
            'account_entitlements_verified' => count(array_filter($items, static fn(array $item): bool => ($item['entitlement_requirements']['entitlement_status'] ?? null) === 'VERIFIED')),
            'product_profile_status_verified' => count(array_filter($items, static fn(array $item): bool => ($item['entitlement_requirements']['product_profile_status'] ?? null) === 'VERIFIED')),
            'endpoint_catalogs_populated' => $count('endpoint_catalog'),
            'endpoint_catalog_entries_total' => array_sum(array_column($items, 'endpoint_catalog_count')),
            'endpoint_catalogs_partial' => count(array_filter($items, static fn(array $item): bool => ($item['catalog_audit']['completeness'] ?? null) === 'PARTIAL_NOT_FULL_REFERENCE_ENUMERATION')),
            'authentication_configured' => false,
            'live_api_connections_verified' => $count('live_connection_verified'),
            'api_calls_performed' => 0,
            'data_policy' => 'ADOBE_OFFICIAL_PUBLIC_DOCUMENTATION_ONLY',
            'families' => $items,
        ];
    }
};
