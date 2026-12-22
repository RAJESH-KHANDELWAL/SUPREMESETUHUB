<?php
/** rate_limits metadata manager for Google Play APP API. */
final class GooglePlayRateLimitsApiModule { public const PROVIDER_ID='google_play'; public const MODULE_ID='rate_limits'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
