<?php
/** clients metadata manager for Razorpay APP API. */
final class RazorpayClientsApiModule { public const PROVIDER_ID='razorpay'; public const MODULE_ID='clients'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
