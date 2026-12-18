<?php
/** lifecycle metadata manager for Stripe APP CORE. */
final class StripeLifecycleCoreModule { public const PROVIDER_ID='stripe'; public const MODULE_ID='lifecycle'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
