<?php
final class AdobeProductCoreManager
{
    public function getMetadata(): array
    {
        $package = basename(__DIR__);
        $slug = preg_replace('/_core_ecosystem$/', '', preg_replace('/^adobe_/', '', $package));
        return ['vendor'=>'Adobe','product_slug'=>$slug,'source_url'=>'https://www.adobe.com/products/catalog.html','catalogue_snapshot_date'=>'2026-11-30','api_status'=>'NOT_ASSESSED','live_connection_verified'=>false];
    }
}
