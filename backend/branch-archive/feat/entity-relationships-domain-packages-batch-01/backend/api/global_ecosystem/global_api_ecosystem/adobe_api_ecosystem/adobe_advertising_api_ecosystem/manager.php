<?php
/** Adobe API assessment manager; anonymous class avoids global class-name collisions. */
return new class {
    public function getMetadata(): array
    {
        $package = basename(__DIR__);
        $slug = preg_replace('/_api_ecosystem$/', '', preg_replace('/^adobe_/', '', $package));
        return ['vendor'=>'Adobe','product_slug'=>$slug,'developer_console_url'=>'https://developer.adobe.com/developer-console/docs/guides/apis-and-services','api_status'=>'NOT_ASSESSED','official_api_documentation'=>null,'authentication_configured'=>false,'live_connection_verified'=>false];
    }
};
