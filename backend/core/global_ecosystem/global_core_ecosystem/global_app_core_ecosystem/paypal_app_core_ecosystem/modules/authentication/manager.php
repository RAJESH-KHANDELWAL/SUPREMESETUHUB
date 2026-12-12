<?php
/** authentication metadata manager for PayPal APP CORE. */
final class PaypalAuthenticationCoreModule { public const PROVIDER_ID='paypal'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
