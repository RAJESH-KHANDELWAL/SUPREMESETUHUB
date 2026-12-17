<?php
/** services metadata manager for Shopify APP CORE. */
final class ShopifyServicesCoreModule { public const PROVIDER_ID='shopify'; public const MODULE_ID='services'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
