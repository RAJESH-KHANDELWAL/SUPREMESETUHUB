<?php
/** adapters metadata manager for PayPal APP API. */
final class PaypalAdaptersApiModule { public const PROVIDER_ID='paypal'; public const MODULE_ID='adapters'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
