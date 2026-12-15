<?php
/** capabilities metadata manager for Stripe APP CORE. */
final class StripeCapabilitiesCoreModule { public const PROVIDER_ID='stripe'; public const MODULE_ID='capabilities'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
