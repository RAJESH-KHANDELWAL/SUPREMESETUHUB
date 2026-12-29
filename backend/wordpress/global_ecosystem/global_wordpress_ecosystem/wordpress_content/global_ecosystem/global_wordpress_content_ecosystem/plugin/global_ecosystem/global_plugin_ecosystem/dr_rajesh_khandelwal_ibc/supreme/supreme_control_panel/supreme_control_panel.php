<?php
/** SUPREME CONTROL PANEL — shared authorized backend control panel. */
if (!defined('ABSPATH')) { exit; }

if (!function_exists('supreme_control_panel_render_page')) {
    function supreme_control_panel_render_page() {
        if (!current_user_can('manage_options')) { return; }
        if (function_exists('supremesetuhub_render_control_plane_panel')) {
            supremesetuhub_render_control_plane_panel('👑 SUPREME CONTROL PANEL 👑');
            return;
        }
        echo '<div class="wrap"><h1>👑 SUPREME CONTROL PANEL 👑</h1><p>Activate SUPREMESETUHUB to access the shared backend connection.</p></div>';
    }
}
add_action('admin_menu', function () {
    add_submenu_page('dr-rajesh-khandelwal-ibc-dashboard', '👑 SUPREME CONTROL PANEL 👑', '👑 SUPREME CONTROL PANEL 👑', 'manage_options', 'supreme-control-panel', 'supreme_control_panel_render_page');
}, 101);
