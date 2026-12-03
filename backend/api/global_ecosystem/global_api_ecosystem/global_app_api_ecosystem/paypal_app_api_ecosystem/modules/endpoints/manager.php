<?php
/** endpoints metadata manager for PayPal APP API. */
final class PaypalEndpointsApiModule { public const PROVIDER_ID='paypal'; public const MODULE_ID='endpoints'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
