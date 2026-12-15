<?php
/** rate_limits metadata manager for DigiLocker APP API. */
final class DigilockerRateLimitsApiModule { public const PROVIDER_ID='digilocker'; public const MODULE_ID='rate_limits'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
