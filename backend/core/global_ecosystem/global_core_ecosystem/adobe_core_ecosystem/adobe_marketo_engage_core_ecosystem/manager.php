<?php
declare(strict_types=1);
/** Product-aware Adobe Core metadata manager shared by unmapped product folders. */
return new class {
    private array $product;
    public function __construct() {
        $package = basename(__DIR__);
        $path = dirname(__DIR__) . '/ADOBE_CORE_PACKAGE_RECONCILIATION.json';
        $report = json_decode((string)file_get_contents($path), true, 512, JSON_THROW_ON_ERROR);
        $matches = array_values(array_filter($report['unmapped_scaffolds'] ?? [], static fn($item) => ($item['package_directory'] ?? null) === $package));
        if (count($matches) !== 1) throw new RuntimeException('ADOBE_PRODUCT_RECORD_NOT_UNIQUE: '.$package);
        $this->product = $matches[0];
    }
    public function getMetadata(): array {
        return array_merge($this->product, ['provider'=>'Adobe','implementation_status'=>'METADATA_ADAPTER_ONLY','api_status'=>'NOT_ASSESSED','live_connection_verified'=>false]);
    }
    public function getReadiness(): array {
        return ['success'=>true,'package_directory'=>basename(__DIR__),'metadata_ready'=>true,'integration_ready'=>false,'status'=>'DISCOVERY_ONLY','blockers'=>['Product-specific Adobe API documentation and entitlement are not verified','No authenticated Adobe connection is configured']];
    }
};
