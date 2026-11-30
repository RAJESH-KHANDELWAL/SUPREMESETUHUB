<?php
declare(strict_types=1);

namespace SupremeSetuHub\Google\Core;

final class GoogleCoreOfferingManager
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
            if (($item['product_id'] ?? null) === $this->offeringId) {
                return [
                    'success' => true,
                    'provider' => 'google',
                    'layer' => 'CORE',
                    'offering_id' => $this->offeringId,
                    'product' => $item,
                    'live_connection_verified' => false,
                ];
            }
        }
        throw new \OutOfBoundsException('UNKNOWN_GOOGLE_OFFERING: ' . $this->offeringId);
    }
}
