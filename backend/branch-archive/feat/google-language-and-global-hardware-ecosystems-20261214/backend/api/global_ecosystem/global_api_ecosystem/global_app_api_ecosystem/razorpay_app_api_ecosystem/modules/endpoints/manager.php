<?php
/** endpoints metadata manager for Razorpay APP API. */
final class RazorpayEndpointsApiModule { public const PROVIDER_ID='razorpay'; public const MODULE_ID='endpoints'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
