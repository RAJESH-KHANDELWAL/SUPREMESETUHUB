<?php
declare(strict_types=1);

namespace SupremeSetuHub\Google\Api;

final class GoogleAPIOfferingManager
{
    public function __construct(private readonly string $offeringId)
    {
        if ($this->offeringId === '') {
            throw new \InvalidArgumentException('GOOGLE_OFFERING_ID_REQUIRED');
        }
    }

    public function status(): array
    {
        $path = __DIR__ . '/offerings.json';
        $raw = file_get_contents($path);
        if ($raw === false) {
            throw new \RuntimeException('GOOGLE_OFFERING_INVENTORY_UNREADABLE');
        }
        $catalog = json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
        foreach (($catalog['product_ecosystems'] ?? []) as $item) {
            if (($item['product_id'] ?? null) !== $this->offeringId) {
                continue;
            }
            $apiName = $item['api'] ?? null;
            $availability = $item['availability'] ?? 'UNKNOWN';
            $apiStatus = $apiName
                ? 'API_DECLARED_ADAPTER_VALIDATION_REQUIRED'
                : (str_contains($availability, 'REVIEW_REQUIRED')
                    ? 'API_DISCOVERY_REVIEW_REQUIRED'
                    : 'NO_PUBLIC_API_DECLARED');
            return [
                'success' => true,
                'provider' => 'google',
                'layer' => 'API',
                'offering_id' => $this->offeringId,
                'api_name' => $apiName,
                'api_status' => $apiStatus,
                'availability' => $availability,
                'endpoint_inventory' => [],
                'endpoint_inventory_status' => $apiName
                    ? 'NOT_ENUMERATED_USE_OFFICIAL_API_DISCOVERY'
                    : (str_contains($availability, 'REVIEW_REQUIRED') ? 'PENDING_DISCOVERY' : 'NOT_APPLICABLE'),
                'live_connection_verified' => false,
            ];
        }
        throw new \OutOfBoundsException('UNKNOWN_GOOGLE_OFFERING: ' . $this->offeringId);
    }
}
