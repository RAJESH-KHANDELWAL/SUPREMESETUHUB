<?php
/**
 * Identity module: dr_rajesh_khandelwal_ibc_official
 * Parent module: SUPREME
 */
if (!defined('ABSPATH')) { exit; }

if (!function_exists('supreme_identity_dr_rajesh_khandelwal_ibc_official_manifest')) {
    function supreme_identity_dr_rajesh_khandelwal_ibc_official_manifest() {
        return array(
            'identity' => 'dr_rajesh_khandelwal_ibc_official',
            'parent_module' => 'SUPREME',
            'parent_brand' => 'DR RAJESH KHANDELWAL IBC',
        );
    }

// Load this profile's independent content and identifier services.
require_once __DIR__ . '/profile.php';

}
