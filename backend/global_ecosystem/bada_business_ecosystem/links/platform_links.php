<?php
declare(strict_types=1);

/** Read the canonical shared registry without duplicating referral URLs. */
function bada_business_platform_registry(): array
{
    $raw = file_get_contents(__DIR__ . '/platform_links.json');
    if ($raw === false) {
        throw new RuntimeException('Bada Business registry unavailable');
    }
    $registry = json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
    if (!is_array($registry) || !isset($registry['referral_owner'], $registry['referral_code'], $registry['links']) || !is_array($registry['links'])) {
        throw new RuntimeException('Invalid Bada Business registry');
    }
    return $registry;
}

function bada_business_list_platform_links(): array
{
    return bada_business_platform_registry()['links'];
}
