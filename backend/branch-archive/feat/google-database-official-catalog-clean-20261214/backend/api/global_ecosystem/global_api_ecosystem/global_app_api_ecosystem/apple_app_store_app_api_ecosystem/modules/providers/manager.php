<?php
/** providers metadata manager for Apple App Store APP API. */
final class AppleAppStoreProvidersApiModule { public const PROVIDER_ID='apple_app_store'; public const MODULE_ID='providers'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
