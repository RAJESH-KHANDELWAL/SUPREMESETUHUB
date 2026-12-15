<?php
/** rate_limits metadata manager for Flipkart APP API. */
final class FlipkartRateLimitsApiModule { public const PROVIDER_ID='flipkart'; public const MODULE_ID='rate_limits'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
