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
}

/**
 * Independent OFFICIAL profile configuration.
 * Never loads or inherits data from dr_rajesh_khandelwal_ibc.
 */
if (!defined('ABSPATH')) { exit; }

if (!function_exists('supreme_identity_dr_rajesh_khandelwal_ibc_official_profile_data')) {
    function supreme_identity_dr_rajesh_khandelwal_ibc_official_profile_data() {
        $json_path = __DIR__ . '/profile_data.json';
        if (!is_readable($json_path)) {
            return new WP_Error('official_profile_data_missing', 'OFFICIAL profile_data.json is missing.');
        }
        $data = json_decode(file_get_contents($json_path), true);
        if (!is_array($data) || ($data['profile_key'] ?? '') !== 'dr_rajesh_khandelwal_ibc_official') {
            return new WP_Error('official_profile_data_invalid', 'OFFICIAL profile data is invalid or has the wrong identity key.');
        }
        if (($data['identity_separation']['independent'] ?? false) !== true) {
            return new WP_Error('official_profile_not_independent', 'OFFICIAL profile must remain independent.');
        }
        return $data;
    }
}

if (!function_exists('supreme_identity_dr_rajesh_khandelwal_ibc_official_ids')) {
    function supreme_identity_dr_rajesh_khandelwal_ibc_official_ids() {
        // Dedicated option namespace: no ID is shared with the first IBC profile.
        $option_key = 'supreme_identity_dr_rajesh_khandelwal_ibc_official_ids';
        $ids = get_option($option_key, false);
        if (is_array($ids) && !empty($ids['usr_id']) && !empty($ids['profile_id']) && !empty($ids['account_id'])) {
            return $ids;
        }
        $ids = array(
            'usr_id' => 'USR-' . strtoupper(wp_generate_uuid4()),
            'profile_id' => 'PRF-' . strtoupper(wp_generate_uuid4()),
            'account_id' => 'ACC-' . strtoupper(wp_generate_uuid4()),
        );
        // add_option avoids overwriting an existing ID set if two requests race.
        add_option($option_key, $ids, '', false);
        $stored = get_option($option_key, $ids);
        return is_array($stored) ? $stored : $ids;
    }
}
