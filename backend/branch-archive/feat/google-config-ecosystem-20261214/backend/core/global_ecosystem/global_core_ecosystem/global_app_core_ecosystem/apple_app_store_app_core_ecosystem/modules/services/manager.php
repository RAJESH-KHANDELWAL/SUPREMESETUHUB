<?php
/** services metadata manager for Apple App Store APP CORE. */
final class AppleAppStoreServicesCoreModule { public const PROVIDER_ID='apple_app_store'; public const MODULE_ID='services'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
