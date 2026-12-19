<?php
/** Canonical SUPREME identity module for 👑 DR RAJESH KHANDELWAL IBC 👑. */
declare(strict_types=1);

$brand = require dirname(__DIR__) . '/supreme_ecosystem/brand_identity.php';

return array_merge($brand, [
    'slug' => 'dr_rajesh_khandelwal_ibc',
    'display_name' => '👑 DR RAJESH KHANDELWAL IBC 👑',
    'brand_icons' => ['left' => '👑', 'right' => '👑'],
    'tagline' => '🌍 GLOBAL BUSINESS COACH 🌍 | 🧠 INDEPENDENT BUSINESS CONSULTANT 🧠',
    'tagline_icons' => [
        'global_business_coach' => ['left' => '🌍', 'right' => '🌍'],
        'independent_business_consultant' => ['left' => '🧠', 'right' => '🧠'],
    ],
    'domain_name' => 'drrajeshkhandelwalibc.com',
    'domain_status' => 'CONFIGURED_METADATA_UNVERIFIED',
    'user_id' => 'supreme-user-dr_rajesh_khandelwal_ibc',
    'company_id' => 'supreme-company-khandelwal-group',
    'business_id' => 'supreme-business-khandelwal-group',
    'profile_id' => 'supreme-profile-dr_rajesh_khandelwal_ibc',
    'page_id' => 'supreme-page-dr_rajesh_khandelwal_ibc',
    'channel_id' => 'supreme-channel-dr_rajesh_khandelwal_ibc',
    'community_id' => 'supreme-community-dr_rajesh_khandelwal_ibc',
    'group_id' => 'supreme-group-dr_rajesh_khandelwal_ibc',
    'scope' => 'SUPREME',
    'status' => 'INTERNAL_REGISTRY_ID_ASSIGNED_EXTERNAL_IDS_UNVERIFIED',
]);
