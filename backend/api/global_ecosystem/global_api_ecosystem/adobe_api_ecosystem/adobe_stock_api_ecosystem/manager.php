<?php
declare(strict_types=1);

return new class {
    private function contract(): array {
        $raw = file_get_contents(__DIR__ . '/api_contract.json');
        if ($raw === false) {
            throw new RuntimeException('ADOBE_STOCK_API_CONTRACT_NOT_READABLE');
        }
        $data = json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
        if (($data['provider'] ?? null) !== 'adobe' || ($data['family_id'] ?? null) !== 'stock') {
            throw new RuntimeException('ADOBE_STOCK_API_CONTRACT_IDENTITY_MISMATCH');
        }
        if (!is_array($data['endpoint_catalog'] ?? null)) {
            throw new RuntimeException('ADOBE_STOCK_ENDPOINT_CATALOG_MUST_BE_A_LIST');
        }
        if (($data['endpoint_catalog_count'] ?? null) !== count($data['endpoint_catalog'])) {
            throw new RuntimeException('ADOBE_STOCK_ENDPOINT_COUNT_MISMATCH');
        }
        return $data;
    }

    public function getMetadata(): array {
        $data = $this->contract();
        return $data + [
            'endpoint_catalog_count' => count($data['endpoint_catalog']),
            'authentication_configured' => false,
            'api_calls_performed' => 0,
            'live_connection_verified' => false,
            'entitlement_verified' => false,
        ];
    }

    public function status(): array {
        return ['success' => true] + $this->getMetadata();
    }

    public function isImplementable(): bool {
        $metadata = $this->getMetadata();
        return ($metadata['entitlement_verified'] ?? false) === true
            && count($metadata['endpoint_catalog']) > 0;
    }
};
