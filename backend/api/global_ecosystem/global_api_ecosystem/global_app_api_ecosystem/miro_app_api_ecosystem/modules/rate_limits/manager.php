<?php
/** rate_limits metadata manager for Miro APP API. */
final class MiroRateLimitsApiModule { public const PROVIDER_ID='miro'; public const MODULE_ID='rate_limits'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
