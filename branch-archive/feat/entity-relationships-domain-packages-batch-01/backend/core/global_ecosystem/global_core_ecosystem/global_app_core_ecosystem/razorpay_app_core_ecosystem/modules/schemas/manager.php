<?php
/** schemas metadata manager for Razorpay APP CORE. */
final class RazorpaySchemasCoreModule { public const PROVIDER_ID='razorpay'; public const MODULE_ID='schemas'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
