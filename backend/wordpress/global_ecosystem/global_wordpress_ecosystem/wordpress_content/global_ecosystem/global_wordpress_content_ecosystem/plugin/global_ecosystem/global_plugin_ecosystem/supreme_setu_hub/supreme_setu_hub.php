<?php
/**
 * Plugin Name: SUPREMESETUHUB
 * Description: Central WordPress integration hub for SUPREME and the DR RAJESH KHANDELWAL IBC plugin.
 * Version: 1.3.7
 * Author: 👑 DR RAJESH KHANDELWAL IBC 👑
 * Text Domain: supremesetuhub
 */
if (!defined('ABSPATH')) {
    exit;
}

define('SUPREMESETUHUB_VERSION', '1.3.7');
define('SUPREMESETUHUB_DIR', plugin_dir_path(__FILE__));
define('SUPREMESETUHUB_URL', plugin_dir_url(__FILE__));

if (!function_exists('supremesetuhub_core_manifest')) {
    function supremesetuhub_core_manifest() {
        return array(
            'hub' => 'SUPREMESETUHUB',
            'brand' => 'DR RAJESH KHANDELWAL IBC',
            'integration_contract' => 'supremesetuhub-wordpress-v1',
            'wordpress_plugins' => array(
                'supremesetuhub/supremesetuhub.php',
                'dr-rajesh-khandelwal-ibc/dr-rajesh-khandelwal-ibc.php',
            ),
            'modules' => array(
                'supreme' => 'SUPREME by SUPREMESETUHUB',
                'supreme_ecosystem' => 'SUPREME ECOSYSTEM by SUPREMESETUHUB',
            ),
        );
    }
}

/**
 * SUPREMESETUHUB WordPress integration registry.
 * Detects the two separately installed first-party plugins without coupling their load order.
 */

if (!function_exists('supremesetuhub_wordpress_connector_status')) {
    function supremesetuhub_wordpress_connector_status() {
        $active_plugins = (array) get_option('active_plugins', array());
        $network_active = (array) get_site_option('active_sitewide_plugins', array());

        $plugin_registry = array(
            'supremesetuhub_core' => array(
                'name' => 'SUPREMESETUHUB',
                'plugin_basename' => 'supremesetuhub/supremesetuhub.php',
            ),
            'dr_rajesh_khandelwal_ibc' => array(
                'name' => 'DR RAJESH KHANDELWAL IBC',
                'plugin_basename' => 'dr-rajesh-khandelwal-ibc/dr-rajesh-khandelwal-ibc.php',
            ),
        );

        foreach ($plugin_registry as $key => $plugin) {
            $basename = $plugin['plugin_basename'];
            $plugin_registry[$key]['active'] = in_array($basename, $active_plugins, true)
                || isset($network_active[$basename]);
        }

        // Retain the legacy module map for clients that already consume this endpoint.
        $ibc_active = $plugin_registry['dr_rajesh_khandelwal_ibc']['active'];

        return array(
            'success' => true,
            'hub' => 'SUPREMESETUHUB',
            'brand' => 'DR RAJESH KHANDELWAL IBC',
            'connector' => 'WordPress',
            'integration_contract' => 'supremesetuhub-wordpress-v1',
            'wordpress_plugins' => $plugin_registry,
            'companion_plugins' => array(
                'supreme' => array(
                    'brand' => 'SUPREME by SUPREMESETUHUB',
                    'active' => $ibc_active,
                    'plugin_basename' => 'dr-rajesh-khandelwal-ibc/dr-rajesh-khandelwal-ibc.php',
                    'note' => 'SUPREME is a module inside the IBC plugin, not a separate WordPress plugin.',
                ),
                'supreme_ecosystem' => array(
                    'brand' => 'SUPREME ECOSYSTEM by SUPREMESETUHUB',
                    'active' => $ibc_active,
                    'plugin_basename' => 'dr-rajesh-khandelwal-ibc/dr-rajesh-khandelwal-ibc.php',
                    'note' => 'SUPREME ECOSYSTEM is a module inside the IBC plugin, not a separate WordPress plugin.',
                ),
            ),
        );
    }
}

add_action('rest_api_init', function () {
    register_rest_route('supremesetuhub/v1', '/connector-status', array(
        'methods' => WP_REST_Server::READABLE,
        'callback' => function () {
            return rest_ensure_response(supremesetuhub_wordpress_connector_status());
        },
        'permission_callback' => '__return_true',
    ));
});

require_once SUPREMESETUHUB_DIR . 'supreme_setu_hub_control_plane.php';
/**
 * Integrated SUPREMESETUHUB API, catalog and ecosystem connector module.
 * Loaded by supremesetuhub.php; this is not a standalone WordPress plugin.
 */


final class SUPREMESETUHUB_Core_Connector {
    const OPTION = 'supremesetuhub_connector_options';
    const DEFAULT_API_BASE = 'https://api.rajeshkhandelwalofficial.com';
    const CACHE_TTL = 300;

    public static function init() {
        add_action('admin_menu', array(__CLASS__, 'admin_menu'));
        add_action('admin_init', array(__CLASS__, 'register_settings'));
        add_action('admin_post_suph_connector_test', array(__CLASS__, 'test_connection'));
        add_shortcode('supremesetuhub_status', array(__CLASS__, 'status_shortcode'));
        add_shortcode('supremesetuhub_pod_catalog', array(__CLASS__, 'pod_catalog_shortcode'));
        add_shortcode('supremesetuhub_digital_catalog', array(__CLASS__, 'digital_catalog_shortcode'));

        // Keep ecosystem features inside this existing DR RAJESH KHANDELWAL IBC plugin.
        add_shortcode('supreme_ecosystem_home', array(__CLASS__, 'ecosystem_home_shortcode'));
        add_shortcode('supreme_snippet_home', array(__CLASS__, 'ecosystem_home_shortcode'));
        add_shortcode('supreme_global_business_ecosystem', array(__CLASS__, 'global_business_ecosystem_shortcode'));
        add_shortcode('supreme_contact', array(__CLASS__, 'contact_shortcode'));
        add_shortcode('supreme_youtag_wellness', array(__CLASS__, 'youtag_wellness_shortcode'));
        add_shortcode('supreme_bada_business', array(__CLASS__, 'bada_business_shortcode'));
        add_shortcode('supreme_print_on_demand', array(__CLASS__, 'pod_catalog_shortcode'));
        add_shortcode('supreme_backend_status', array(__CLASS__, 'status_shortcode'));
    }

    private static function options() {
        $value = get_option(self::OPTION, array());
        return is_array($value) ? $value : array();
    }

    private static function api_base() {
        $options = self::options();
        $base = isset($options['api_base']) ? trim((string) $options['api_base']) : '';
        if ($base === '') {
            $base = self::DEFAULT_API_BASE;
        }
        $base = esc_url_raw($base, array('https'));
        return untrailingslashit($base);
    }

    private static function request_json($path, $use_cache = true) {
        $base = self::api_base();
        if (!$base || !wp_http_validate_url($base) || strpos($base, 'https://') !== 0) {
            return new WP_Error('suph_api_url_missing', __('Set a valid HTTPS API base URL in Settings → SUPREMESETUHUB.', 'supremesetuhub'));
        }

        $cache_key = 'suph_' . md5($base . '|' . $path);
        if ($use_cache) {
            $cached = get_transient($cache_key);
            if ($cached !== false) {
                return $cached;
            }
        }

        $response = wp_safe_remote_get($base . $path, array(
            'timeout' => 8,
            'redirection' => 2,
            'headers' => array('Accept' => 'application/json'),
            'user-agent' => 'SUPREMESETUHUB-WordPress/1.0',
        ));

        if (is_wp_error($response)) {
            return $response;
        }

        $status = (int) wp_remote_retrieve_response_code($response);
        if ($status < 200 || $status >= 300) {
            return new WP_Error('suph_api_http_' . $status, sprintf(__('SUPREMESETUHUB API returned HTTP %d.', 'supremesetuhub'), $status));
        }

        $decoded = json_decode(wp_remote_retrieve_body($response), true);
        if (!is_array($decoded)) {
            return new WP_Error('suph_api_invalid_json', __('The API response was not valid JSON.', 'supremesetuhub'));
        }

        if ($use_cache) {
            set_transient($cache_key, $decoded, self::CACHE_TTL);
        }
        return $decoded;
    }

    public static function admin_menu() {
        add_submenu_page(
            'supremesetuhub',
            __('SUPREMESETUHUB API & Catalog', 'supremesetuhub'),
            __('API & Catalog', 'supremesetuhub'),
            'manage_options',
            'supremesetuhub-api-catalog',
            array(__CLASS__, 'settings_page')
        );
    }

    public static function register_settings() {
        register_setting('suph_connector_settings', self::OPTION, array(
            'type' => 'array',
            'sanitize_callback' => array(__CLASS__, 'sanitize_options'),
            'default' => array('api_base' => self::DEFAULT_API_BASE),
        ));
    }

    public static function sanitize_options($input) {
        $input = is_array($input) ? $input : array();
        $url = isset($input['api_base']) ? trim((string) $input['api_base']) : '';
        if ($url === '') {
            return array('api_base' => '');
        }
        $url = esc_url_raw($url, array('https'));
        if (!$url || strpos($url, 'https://') !== 0 || !wp_http_validate_url($url)) {
            add_settings_error(self::OPTION, 'invalid_api_base', __('Enter a valid HTTPS API base URL, for example https://api.example.com.', 'supremesetuhub'));
            return self::options();
        }
        return array('api_base' => untrailingslashit($url));
    }

    public static function settings_page() {
        if (!current_user_can('manage_options')) {
            return;
        }
        $options = self::options();
        ?>
        <div class="wrap">
            <h1><?php esc_html_e('SUPREMESETUHUB API & Catalog', 'supremesetuhub'); ?></h1>
            <p><?php esc_html_e('Connect this WordPress site to your deployed FastAPI backend. Use the public HTTPS API base URL only; never paste passwords, API keys, or hosting credentials here.', 'supremesetuhub'); ?></p>
            <?php settings_errors(self::OPTION); ?>
            <form method="post" action="options.php">
                <?php settings_fields('suph_connector_settings'); ?>
                <table class="form-table" role="presentation">
                    <tr>
                        <th scope="row"><label for="suph-api-base"><?php esc_html_e('Backend API Base URL', 'supremesetuhub'); ?></label></th>
                        <td>
                            <input id="suph-api-base" class="regular-text" type="url" name="<?php echo esc_attr(self::OPTION); ?>[api_base]" value="<?php echo esc_attr(!empty($options['api_base']) ? $options['api_base'] : self::DEFAULT_API_BASE); ?>" placeholder="https://api.rajeshkhandelwalofficial.com" required />
                            <p class="description"><?php esc_html_e('Do not include a trailing slash or an endpoint path.', 'supremesetuhub'); ?></p>
                        </td>
                    </tr>
                </table>
                <?php submit_button(__('Save API URL', 'supremesetuhub')); ?>
            </form>
            <hr />
            <h2><?php esc_html_e('Connection test', 'supremesetuhub'); ?></h2>
            <p><?php esc_html_e('Save the API URL first, then test the backend health endpoint.', 'supremesetuhub'); ?></p>
            <form method="post" action="<?php echo esc_url(admin_url('admin-post.php')); ?>">
                <input type="hidden" name="action" value="suph_connector_test" />
                <?php wp_nonce_field('suph_connector_test'); ?>
                <?php submit_button(__('Test Backend Connection', 'supremesetuhub'), 'secondary', 'submit', false); ?>
            </form>
            <?php if (isset($_GET['suph_test'])): ?>
                <p><strong><?php echo esc_html(sanitize_text_field(wp_unslash($_GET['suph_test']))); ?></strong></p>
            <?php endif; ?>
            <h2><?php esc_html_e('Shortcodes', 'supremesetuhub'); ?></h2>
            <ul>
                <li><code>[supremesetuhub_status]</code> — backend health status</li>
                <li><code>[supremesetuhub_pod_catalog market="IN"]</code> — print-on-demand estimate catalog</li>
                <li><code>[supremesetuhub_digital_catalog market="IN"]</code> — published digital designs catalog</li>
            </ul>
            <p><?php esc_html_e('Catalog prices are estimates or configured listing prices. This connector does not process payments, create print orders, or deliver paid downloads.', 'supremesetuhub'); ?></p>
        </div>
        <?php
    }

    public static function test_connection() {
        if (!current_user_can('manage_options')) {
            wp_die(esc_html__('You are not allowed to test this connection.', 'supremesetuhub'));
        }
        check_admin_referer('suph_connector_test');
        // Bypass the transient cache so this button reports current server state.
        $health = self::request_json('/health', false);
        if (is_wp_error($health)) {
            $message = 'Health check failed: ' . $health->get_error_message();
        } elseif (!isset($health['status']) || strtolower((string) $health['status']) !== 'healthy') {
            $health_status = isset($health['status']) ? sanitize_text_field((string) $health['status']) : 'missing';
            $message = 'Health endpoint responded, but status is not healthy (status: ' . $health_status . '). Check backend logs and deployment.';
        } else {
            $catalog = self::request_json('/api/v1/print-on-demand/public/catalog?market=IN', false);
            if (is_wp_error($catalog)) {
                $message = 'Backend health OK; POD catalog check failed: ' . $catalog->get_error_message();
            } elseif (!isset($catalog['data']['products']) || !is_array($catalog['data']['products'])) {
                $message = 'Backend health OK; POD catalog endpoint responded but its data.products field is missing. Check the deployed API version.';
            } else {
                $product_count = count($catalog['data']['products']);
                $message = 'Connection successful: API healthy; POD catalog endpoint OK (' . $product_count . ' product records). Prices are estimates, and checkout/fulfilment are separate launch gates.';
            }
        }
        wp_safe_redirect(add_query_arg(array(
            'page' => 'supremesetuhub-api-catalog',
            'suph_test' => $message,
        ), admin_url('admin.php')));
        exit;
    }

    public static function status_shortcode() {
        $result = self::request_json('/health');
        if (is_wp_error($result)) {
            return '<p class="suph-status suph-status-error">' . esc_html($result->get_error_message()) . '</p>';
        }
        $status = isset($result['status']) ? sanitize_text_field((string) $result['status']) : 'reachable';
        return '<p class="suph-status">' . esc_html(sprintf(__('SUPREMESETUHUB backend: %s', 'supremesetuhub'), $status)) . '</p>';
    }

    public static function pod_catalog_shortcode($atts) {
        $atts = shortcode_atts(array('market' => 'IN'), $atts, 'supremesetuhub_pod_catalog');
        $market = strtoupper(sanitize_text_field($atts['market']));
        if (!in_array($market, array('IN', 'GLOBAL'), true)) {
            $market = 'IN';
        }
        $result = self::request_json('/api/v1/print-on-demand/public/catalog?market=' . rawurlencode($market));
        if (is_wp_error($result) || empty($result['data']['products']) || !is_array($result['data']['products'])) {
            return '<p class="suph-catalog-error">' . esc_html(is_wp_error($result) ? $result->get_error_message() : __('POD catalog is unavailable. Please try again later.', 'supremesetuhub')) . '</p>';
        }
        $data = $result['data'];
        $currency = isset($data['currency']) ? sanitize_text_field($data['currency']) : ($market === 'IN' ? 'INR' : 'USD');
        $html = '<div class="suph-catalog" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:16px">';
        foreach ($data['products'] as $item) {
            $name = isset($item['name']) ? sanitize_text_field($item['name']) : '';
            $category = isset($item['category']) ? sanitize_text_field($item['category']) : '';
            $description = isset($item['description']) ? sanitize_text_field($item['description']) : '';
            $price = isset($item['standard_from']) ? number_format_i18n((float) $item['standard_from'], 2) : '';
            $premium = isset($item['premium_from']) ? number_format_i18n((float) $item['premium_from'], 2) : '';
            $html .= '<article style="border:1px solid #d8e2f0;border-radius:10px;padding:16px">';
            $html .= '<h3>' . esc_html($name) . '</h3><p>' . esc_html($category) . '</p><p>' . esc_html($description) . '</p>';
            $html .= '<p><strong>' . esc_html($currency . ' ' . $price) . '</strong> ' . esc_html__('standard estimate', 'supremesetuhub') . '</p>';
            $html .= '<p>' . esc_html($currency . ' ' . $premium) . ' ' . esc_html__('premium estimate', 'supremesetuhub') . '</p>';
            $html .= '</article>';
        }
        $html .= '</div><p class="suph-price-notice">' . esc_html(isset($data['pricing_notice']) ? $data['pricing_notice'] : __('Prices are estimates and must be confirmed with a fulfillment provider.', 'supremesetuhub')) . '</p>';
        return $html;
    }

    public static function digital_catalog_shortcode($atts) {
        $atts = shortcode_atts(array('market' => 'IN', 'limit' => 24), $atts, 'supremesetuhub_digital_catalog');
        $market = strtoupper(sanitize_text_field($atts['market']));
        if (!in_array($market, array('IN', 'GLOBAL'), true)) {
            $market = 'IN';
        }
        $limit = max(1, min(100, absint($atts['limit'])));
        $result = self::request_json('/api/v1/digital-marketplace/catalog?market=' . rawurlencode($market) . '&limit=' . $limit);
        if (is_wp_error($result) || empty($result['data']['designs']) || !is_array($result['data']['designs'])) {
            return '<p class="suph-catalog-error">' . esc_html(is_wp_error($result) ? $result->get_error_message() : __('No published digital designs are available yet.', 'supremesetuhub')) . '</p>';
        }
        $html = '<div class="suph-digital-catalog" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:16px">';
        foreach ($result['data']['designs'] as $item) {
            $title = isset($item['title']) ? sanitize_text_field($item['title']) : '';
            $description = isset($item['description']) ? sanitize_text_field($item['description']) : '';
            $category = isset($item['category']) ? sanitize_text_field($item['category']) : '';
            $preview = isset($item['preview_url']) ? esc_url($item['preview_url']) : '';
            $price = isset($item['price']) ? sanitize_text_field((string) $item['price']) : '';
            $currency = isset($item['currency_code']) ? sanitize_text_field($item['currency_code']) : ($market === 'IN' ? 'INR' : 'USD');
            $html .= '<article style="border:1px solid #d8e2f0;border-radius:10px;padding:16px">';
            if ($preview) {
                $html .= '<img loading="lazy" alt="' . esc_attr($title) . '" src="' . $preview . '" style="width:100%;height:auto;border-radius:6px" />';
            }
            $html .= '<h3>' . esc_html($title) . '</h3><p>' . esc_html($category) . '</p><p>' . esc_html($description) . '</p><p><strong>' . esc_html($currency . ' ' . $price) . '</strong></p>';
            $html .= '</article>';
        }
        $html .= '</div><p>' . esc_html__('Checkout and paid download delivery are not enabled yet. Contact the site owner for availability.', 'supremesetuhub') . '</p>';
        return $html;
    }

    /**
     * Single-plugin ecosystem landing page. Styling is scoped to this component.
     */
    public static function ecosystem_home_shortcode($atts = array()) {
        $atts = shortcode_atts(array(
            'pod_url' => home_url('/print-on-demand/'),
            'digital_url' => home_url('/digital-store/'),
            'services_url' => home_url('/services/'),
            'about_url' => home_url('/about/'),
        ), $atts, 'supreme_ecosystem_home');
        $cards = array(
            array('icon' => '🎨', 'title' => 'SUPREME PRINT ON DEMAND', 'desc' => 'Explore customizable products and creative merchandise.', 'url' => $atts['pod_url'], 'cta' => 'EXPLORE POD'),
            array('icon' => '💻', 'title' => 'DIGITAL STORE', 'desc' => 'Discover digital products and creative resources as they become available.', 'url' => $atts['digital_url'], 'cta' => 'EXPLORE DIGITAL'),
            array('icon' => '🚀', 'title' => 'DIGITAL SERVICES', 'desc' => 'Explore website, online presence and digital business services.', 'url' => $atts['services_url'], 'cta' => 'VIEW SERVICES'),
            array('icon' => '🌍', 'title' => 'OUR MISSION', 'desc' => 'One connected digital ecosystem bringing ideas and services together.', 'url' => $atts['about_url'], 'cta' => 'LEARN MORE'),
        );
        ob_start(); ?>
        <section class="suph-ecosystem" aria-label="SUPREME ECOSYSTEM">
          <style>
            .suph-ecosystem{--se-blue:#0b5cff;--se-ink:#101828;--se-muted:#475467;color:var(--se-ink);font-family:inherit}
            .suph-ecosystem *{box-sizing:border-box}.suph-ecosystem-hero{padding:clamp(28px,6vw,64px);border-radius:24px;background:linear-gradient(135deg,#071b49,#0b5cff 65%,#62a5ff);color:#fff;overflow:hidden}
            .suph-ecosystem-hero h1{color:#fff;font-size:clamp(2rem,5vw,3.5rem);line-height:1.08;margin:.7rem 0 1rem}.suph-ecosystem-hero p{max-width:760px;font-size:1.08rem;line-height:1.7;margin:0 0 22px}
            .suph-eco-btn{display:inline-block;background:#fff;color:#0b45bd!important;padding:12px 18px;border-radius:12px;font-weight:900;text-decoration:none!important;margin:4px 8px 4px 0}
            .suph-eco-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));gap:16px;margin-top:16px}.suph-eco-card{padding:22px;border:1px solid #dce5f2;border-radius:18px;background:#fff;box-shadow:0 8px 28px rgba(16,24,40,.05);display:flex;flex-direction:column;align-items:flex-start;min-height:210px}
            .suph-eco-card h2{font-size:1.08rem;line-height:1.4;margin:12px 0 8px}.suph-eco-card p{color:var(--se-muted);line-height:1.65;margin:0 0 18px}.suph-eco-card a{margin-top:auto;color:var(--se-blue);font-weight:900;text-decoration:none}
            .suph-eco-note{margin-top:18px;padding:14px 16px;background:#f2f6ff;border-radius:12px;color:#344054;font-size:.93rem}
          </style>
          <div class="suph-ecosystem-hero">
            <div><strong>ONE CONNECTED DIGITAL WORLD</strong></div>
            <h1>👑 SUPREME ECOSYSTEM</h1>
            <p>Welcome to SUPREMESETUHUB — a growing digital platform connecting products, creative ideas and online services.</p>
            <a class="suph-eco-btn" href="<?php echo esc_url($atts['pod_url']); ?>">🎨 SUPREME PRINT ON DEMAND</a>
            <a class="suph-eco-btn" href="<?php echo esc_url($atts['services_url']); ?>">🚀 EXPLORE SERVICES</a>
          </div>
          <h2>EXPLORE THE ECOSYSTEM</h2>
          <div class="suph-eco-grid">
          <?php foreach ($cards as $card) : ?>
            <article class="suph-eco-card"><div aria-hidden="true" style="font-size:2rem"><?php echo esc_html($card['icon']); ?></div>
              <h2><?php echo esc_html($card['title']); ?></h2><p><?php echo esc_html($card['desc']); ?></p>
              <a href="<?php echo esc_url($card['url']); ?>"><?php echo esc_html($card['cta']); ?> →</a>
            </article>
          <?php endforeach; ?>
          </div>
          <p class="suph-eco-note"><strong>Important:</strong> Catalog listings and displayed prices may be estimates. Checkout, payment and fulfilment are not enabled merely by displaying this page.</p>
        </section>
        <?php
        return ob_get_clean();
    }

    /**
     * Link to the backend-served ecosystem as a normal page, without an embedded frame.
     */
    public static function global_business_ecosystem_shortcode() {
        $base = self::api_base();
        if (!$base || !wp_http_validate_url($base)) {
            return '<p class="suph-catalog-error">' . esc_html__('Set the backend HTTPS URL under Settings → SUPREMESETUHUB first.', 'supremesetuhub') . '</p>';
        }
        $url = $base . '/api/v1/frontend/global-business-ecosystem';
        return '<section class="suph-global-ecosystem" style="box-sizing:border-box;width:100%;max-width:100%;padding:clamp(20px,4vw,40px);border:1px solid #d8e2f0;border-radius:16px;background:#f7faff"><h2>' . esc_html__('SUPREME GLOBAL BUSINESS ECOSYSTEM', 'supremesetuhub') . '</h2><p>' . esc_html__('Open the live ecosystem as a normal page, without an embedded frame or nested scrollbar.', 'supremesetuhub') . '</p><a href="' . esc_url($url) . '" target="_blank" rel="noopener noreferrer" style="display:inline-block;padding:12px 18px;border-radius:10px;background:#0b5cff;color:#fff;text-decoration:none;font-weight:800">' . esc_html__('OPEN GLOBAL BUSINESS ECOSYSTEM', 'supremesetuhub') . ' →</a></section>';
    }

    public static function contact_shortcode() {
        $html = '<section class="suph-brand-panel" style="padding:24px;border:1px solid #d8e2f0;border-radius:16px;background:#f7faff">';
        $html .= '<h2>' . esc_html__('CONTACT DR RAJESH KHANDELWAL IBC', 'supremesetuhub') . '</h2>';
        $html .= '<p>' . esc_html__('For business enquiries, website projects and collaboration, use the contact options published on this website.', 'supremesetuhub') . '</p>';
        $html .= '<a href="' . esc_url(home_url('/contact/')) . '" style="display:inline-block;padding:11px 16px;background:#0b5cff;color:#fff;border-radius:10px;text-decoration:none;font-weight:700">' . esc_html__('OPEN CONTACT PAGE', 'supremesetuhub') . '</a></section>';
        return $html;
    }

    public static function youtag_wellness_shortcode() {
        return '<section class="suph-brand-panel" style="padding:24px;border:1px solid #d8e2f0;border-radius:16px"><h2>YOUTAG WELLNESS</h2><p>' .
            esc_html__('Explore the YOUTAG WELLNESS business information and available offerings. Confirm current plans, terms and prices with the provider before making a purchase.', 'supremesetuhub') .
            '</p></section>';
    }

    public static function bada_business_shortcode() {
        return '<section class="suph-brand-panel" style="padding:24px;border:1px solid #d8e2f0;border-radius:16px"><h2>BADA BUSINESS</h2><p>' .
            esc_html__('Business learning and entrepreneurship resources. Review the provider’s current program details, fees and terms directly before enrolling.', 'supremesetuhub') .
            '</p></section>';
    }

}

SUPREMESETUHUB_Core_Connector::init();

/**
 * First-party updater client for the SUPREME UPDATE SERVER.
 * The API server publishes packages; GitHub is not used for update delivery.
 */

if (!function_exists('supremesetuhub_update_server_url')) {
    function supremesetuhub_update_server_url() {
        $default = 'https://supremesetuhub-3v4e.onrender.com';
        if (defined('SUPREME_UPDATE_SERVER_URL') && SUPREME_UPDATE_SERVER_URL) {
            $default = SUPREME_UPDATE_SERVER_URL;
        }
        return untrailingslashit(esc_url_raw(apply_filters('supremesetuhub_update_server_url', $default)));
    }
}

if (!function_exists('supremesetuhub_update_catalog')) {
    function supremesetuhub_update_catalog() {
        // Mirror releases replace both gates together, outside the standalone updater.
        if (defined('SUPREME_SETU_HUB_GATE_FILE')) { return array(); }
        return array(
            'supremesetuhub/supremesetuhub.php' => array(
                'slug' => 'supremesetuhub',
                'name' => 'SUPREMESETUHUB',
            ),
            'dr-rajesh-khandelwal-ibc/dr-rajesh-khandelwal-ibc.php' => array(
                'slug' => 'dr-rajesh-khandelwal-ibc',
                'name' => 'DR RAJESH KHANDELWAL IBC',
            ),
        );
    }
}

if (!function_exists('supremesetuhub_update_metadata')) {
    function supremesetuhub_update_metadata($plugin_file, $installed_version) {
        $catalog = supremesetuhub_update_catalog();
        if (!isset($catalog[$plugin_file])) { return null; }

        $slug = $catalog[$plugin_file]['slug'];
        $url = add_query_arg(
            array('installed_version' => $installed_version),
            supremesetuhub_update_server_url() . '/api/v1/supreme-updates/check/' . rawurlencode($slug)
        );
        $response = wp_safe_remote_get($url, array(
            'timeout' => 20,
            'redirection' => 2,
            'headers' => array('Accept' => 'application/json', 'User-Agent' => 'SUPREMESETUHUB-WordPress-Updater'),
        ));
        if (is_wp_error($response) || 200 !== wp_remote_retrieve_response_code($response)) {
            return null;
        }
        $data = json_decode(wp_remote_retrieve_body($response), true);
        if (!is_array($data) || empty($data['success']) || empty($data['latest_version'])) {
            return null;
        }
        if (empty($data['package']) || empty($data['sha256']) || !preg_match('/^[a-f0-9]{64}$/i', $data['sha256'])) {
            return null;
        }
        $data['package'] = (0 === strpos($data['package'], 'https://') || 0 === strpos($data['package'], 'http://'))
            ? $data['package']
            : supremesetuhub_update_server_url() . '/' . ltrim($data['package'], '/');
        $data['_plugin_name'] = $catalog[$plugin_file]['name'];
        return $data;
    }
}

add_filter('pre_set_site_transient_update_plugins', function ($transient) {
    if (!is_object($transient) || empty($transient->checked)) { return $transient; }
    if (!isset($transient->response) || !is_array($transient->response)) { $transient->response = array(); }
    if (!isset($transient->no_update) || !is_array($transient->no_update)) { $transient->no_update = array(); }

    foreach (supremesetuhub_update_catalog() as $plugin_file => $config) {
        if (!isset($transient->checked[$plugin_file])) { continue; }
        $installed = (string) $transient->checked[$plugin_file];
        $metadata = supremesetuhub_update_metadata($plugin_file, $installed);
        if (!$metadata) { continue; }

        if (version_compare($metadata['latest_version'], $installed, '>') && !empty($metadata['update_available'])) {
            $package_url = esc_url_raw($metadata['package']);
            set_site_transient(
                'supreme_update_sha256_' . md5($package_url),
                strtolower($metadata['sha256']),
                2 * DAY_IN_SECONDS
            );
            $transient->response[$plugin_file] = (object) array(
                'id' => supremesetuhub_update_server_url(),
                'slug' => $config['slug'],
                'plugin' => $plugin_file,
                'new_version' => sanitize_text_field($metadata['latest_version']),
                'url' => esc_url_raw($metadata['homepage'] ?? ''),
                'package' => $package_url,
                'tested' => sanitize_text_field($metadata['tested'] ?? ''),
                'requires' => sanitize_text_field($metadata['requires'] ?? '5.8'),
                'requires_php' => sanitize_text_field($metadata['requires_php'] ?? '7.4'),
            );
            unset($transient->no_update[$plugin_file]);
        } else {
            $transient->no_update[$plugin_file] = (object) array(
                'id' => supremesetuhub_update_server_url(),
                'slug' => $config['slug'],
                'plugin' => $plugin_file,
                'new_version' => $installed,
                'url' => '',
                'package' => '',
            );
            unset($transient->response[$plugin_file]);
        }
    }
    return $transient;
});

add_filter('plugins_api', function ($result, $action, $args) {
    if ('plugin_information' !== $action || empty($args->slug)) { return $result; }
    foreach (supremesetuhub_update_catalog() as $plugin_file => $config) {
        if ($config['slug'] !== $args->slug) { continue; }
        $installed = '';
        if (!function_exists('get_plugins')) {
            require_once ABSPATH . 'wp-admin/includes/plugin.php';
        }
        $plugins = get_plugins();
        if (isset($plugins[$plugin_file]['Version'])) {
            $installed = $plugins[$plugin_file]['Version'];
        }
        $metadata = supremesetuhub_update_metadata($plugin_file, $installed);
        if (!$metadata) { return $result; }
        return (object) array(
            'name' => $config['name'],
            'slug' => $config['slug'],
            'version' => sanitize_text_field($metadata['latest_version']),
            'author' => 'DR RAJESH KHANDELWAL IBC',
            'homepage' => esc_url_raw($metadata['homepage'] ?? ''),
            'download_link' => esc_url_raw($metadata['package']),
            'sections' => array(
                'description' => esc_html($config['name']) . ' — official first-party plugin.',
                'changelog' => wp_kses_post(nl2br(esc_html($metadata['notes'] ?? ''))),
            ),
        );
    }
    return $result;
}, 20, 3);

/** Verify the package SHA-256 before WordPress installs it. */
add_filter('upgrader_pre_download', function ($reply, $package, $upgrader, $hook_extra) {
    $server = supremesetuhub_update_server_url();
    if (0 !== strpos((string) $package, $server . '/')) { return $reply; }

    $expected = get_site_transient('supreme_update_sha256_' . md5((string) $package));
    if (!is_string($expected) || !preg_match('/^[a-f0-9]{64}$/', $expected)) {
        return new WP_Error('supreme_update_checksum_missing', 'SUPREME UPDATE SERVER checksum metadata is missing. Please check for updates again.');
    }

    require_once ABSPATH . 'wp-admin/includes/file.php';
    $downloaded = download_url($package, 300);
    if (is_wp_error($downloaded)) { return $downloaded; }

    $actual = hash_file('sha256', $downloaded);
    if (!is_string($actual) || !hash_equals($expected, strtolower($actual))) {
        @unlink($downloaded);
        return new WP_Error('supreme_update_checksum_failed', 'SUPREME UPDATE SERVER package SHA-256 verification failed. The plugin was not installed.');
    }
    delete_site_transient('supreme_update_sha256_' . md5((string) $package));
    return $downloaded;
}, 10, 4);

/** Enable WordPress automatic updates for both first-party plugins. */
add_filter('auto_update_plugin', function ($update, $item) {
    $plugin_file = isset($item->plugin) ? $item->plugin : '';
    return isset(supremesetuhub_update_catalog()[$plugin_file]) ? true : $update;
}, 20, 2);


register_activation_hook(defined('SUPREME_SETU_HUB_GATE_FILE') ? SUPREME_SETU_HUB_GATE_FILE : __FILE__, function () {
    update_option('supremesetuhub_plugin_version', SUPREMESETUHUB_VERSION);
});

add_action('admin_menu', function () {
    add_submenu_page(
        'supremesetuhub',
        '🧩 First-party Plugins',
        '🧩 Plugins',
        'manage_options',
        'supremesetuhub-plugins',
        function () {
            if (!current_user_can('manage_options')) { return; }
            if (!function_exists('get_plugins')) { require_once ABSPATH . 'wp-admin/includes/plugin.php'; }
            $plugins = get_plugins();
            $targets = array(
                'supremesetuhub/supremesetuhub.php' => 'SUPREMESETUHUB',
                'dr-rajesh-khandelwal-ibc/dr-rajesh-khandelwal-ibc.php' => 'DR RAJESH KHANDELWAL IBC',
            );
            $active = (array) get_option('active_plugins', array());
            $network = is_multisite() ? (array) get_site_option('active_sitewide_plugins', array()) : array();
            echo '<div class="wrap"><h1>👑 SUPREMESETUHUB 👑</h1><h2>🧩 FIRST-PARTY PLUGINS</h2>';
            echo '<table class="widefat striped"><thead><tr><th>Plugin</th><th>Plugin file</th><th>Installation</th><th>Activation</th></tr></thead><tbody>';
            foreach ($targets as $file => $label) {
                $installed = isset($plugins[$file]);
                $enabled = in_array($file, $active, true) || isset($network[$file]);
                echo '<tr><td>👑 ' . esc_html($label) . ' 👑</td><td><code>' . esc_html($file) . '</code></td><td>' . ($installed ? 'Installed' : 'Not installed') . '</td><td>' . ($enabled ? 'Active' : 'Inactive') . '</td></tr>';
            }
            echo '</tbody></table></div>';
        }
    );
}, 99);

add_action('admin_menu', function () {
    add_menu_page(
        '👑 SUPREMESETUHUB 👑',
        '👑 SUPREMESETUHUB 👑',
        'manage_options',
        'supremesetuhub',
        function () {
            if (!current_user_can('manage_options')) { return; }

            $status = supremesetuhub_wordpress_connector_status();
            echo '<div class="wrap"><h1>👑 SUPREMESETUHUB 👑</h1>';
            echo '<h2>👑 DR RAJESH KHANDELWAL IBC 👑</h2>';
            echo '<p>Unified WordPress integration registry</p>';
            echo '<table class="widefat striped"><thead><tr><th>Plugin</th><th>Plugin path</th><th>Status</th></tr></thead><tbody>';

            foreach ($status['wordpress_plugins'] as $plugin) {
                echo '<tr><td>' . esc_html($plugin['name']) . '</td>';
                echo '<td><code>' . esc_html($plugin['plugin_basename']) . '</code></td>';
                echo '<td>' . esc_html($plugin['active'] ? 'Active' : 'Inactive') . '</td></tr>';
            }

            echo '</tbody></table>';
            echo '<p><strong>Integration contract:</strong> <code>supremesetuhub-wordpress-v1</code></p>';
            echo '<h2>👑 FOUR BRAND IDENTITIES 👑</h2>';
            echo '<table class="widefat striped"><thead><tr><th>Brand Identity</th><th>Identity ID</th><th>Type</th></tr></thead><tbody>';
            $identities = array(
                array('RAJESH KHANDELWAL', 'RAJESHKHANDELWAL', 'Primary brand identity'),
                array('RAJESH KHANDELWAL OFFICIAL', 'RAJESHKHANDELWALOFFICIAL', 'Official brand identity'),
                array('DR RAJESH KHANDELWAL IBC', 'DRRAJESHKHANDELWALIBC', 'IBC brand identity'),
                array('DR RAJESH KHANDELWAL IBC OFFICIAL', 'DRRAJESHKHANDELWALIBCOFFICIAL', 'Official IBC identity'),
            );
            foreach ($identities as $identity) {
                echo '<tr><td>👑 ' . esc_html($identity[0]) . ' 👑</td><td><code>' . esc_html($identity[1]) . '</code></td><td>' . esc_html($identity[2]) . '</td></tr>';
            }
            echo '</tbody></table>';
            echo '<p>SUPREME and SUPREME ECOSYSTEM remain modules inside the DR RAJESH KHANDELWAL IBC plugin.</p>';
            echo '<p>REST status: <code>/wp-json/supremesetuhub/v1/connector-status</code></p></div>';
        },
        'data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2NCA2NCI+PHBhdGggZmlsbD0iI0Q0QUYzNyIgZD0iTTUgMTdsMTQgMTJMMzEgNmwxMyAyMyAxNS0xMi02IDM0SDExTDUgMTd6bTggMzloMzh2NEgxM3oiLz48L3N2Zz4='
    );
});


/** Explicit dashboard entry for the SUPREMESETUHUB plugin. */
if (!function_exists('supremesetuhub_render_dashboard')) {
    function supremesetuhub_render_dashboard() {
        if (!current_user_can('manage_options')) { return; }
        $status = supremesetuhub_wordpress_connector_status();
        echo '<div class="wrap"><h1>👑 SUPREMESETUHUB DASHBOARD 👑</h1>';
        echo '<p>Central control and integration overview for the first-party WordPress plugins.</p>';
        echo '<h2>Plugin status</h2><table class="widefat striped"><thead><tr><th>Plugin</th><th>Plugin file</th><th>Status</th></tr></thead><tbody>';
        foreach ($status['wordpress_plugins'] as $plugin) {
            echo '<tr><td>' . esc_html($plugin['name']) . '</td><td><code>' . esc_html($plugin['plugin_basename']) . '</code></td><td>' . esc_html($plugin['active'] ? 'Active' : 'Inactive') . '</td></tr>';
        }
        echo '</tbody></table>';
        echo '<h2>Available areas</h2><ul><li>First-party Plugins</li><li>WordPress Connector</li><li>Shared Database &amp; FTP Control Plane</li><li>SUPREME and SUPREME ECOSYSTEM modules (managed by the IBC plugin)</li></ul>';
        echo '<p><a class="button button-primary" href="' . esc_url(admin_url('admin.php?page=supremesetuhub-plugins')) . '">Open First-party Plugins</a></p>';
        echo '<p class="description">This dashboard reports WordPress plugin activation state. It does not claim that external databases, FTP servers, APIs, or providers are connected or healthy.</p></div>';
    }
}

add_action('admin_menu', function () {
    add_submenu_page(
        'supremesetuhub',
        '👑 SUPREMESETUHUB DASHBOARD 👑',
        '👑 Dashboard 👑',
        'manage_options',
        'supremesetuhub-dashboard',
        'supremesetuhub_render_dashboard'
    );
}, 99);
