<?php
/** SUPREME ECOSYSTEM identity metadata; no credentials stored. */
declare(strict_types=1);
return array_merge(
    require __DIR__ . '/brand_identity.php',
    [
        'display_name' => '👑 DR RAJESH KHANDELWAL IBC 👑',
        'brand_icons' => ['left' => '👑', 'right' => '👑'],
        'tagline' => '🌍 GLOBAL BUSINESS COACH 🌍 | 🧠 INDEPENDENT BUSINESS CONSULTANT 🧠',
        'tagline_icons' => [
            'global_business_coach' => ['left' => '🌍', 'right' => '🌍'],
            'independent_business_consultant' => ['left' => '🧠', 'right' => '🧠'],
        ],
        'slug' => 'dr_rajesh_khandelwal_ibc',
        'scope' => 'SUPREME_ECOSYSTEM',
        'status' => 'REGISTERED_METADATA',
    ]
);
