<?php
/** rate_limits metadata manager for Adobe APP API. */
final class AdobeRateLimitsApiModule { public const PROVIDER_ID='adobe'; public const MODULE_ID='rate_limits'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
