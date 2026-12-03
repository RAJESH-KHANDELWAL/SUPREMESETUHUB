<?php
/** adapters metadata manager for Paytm APP API. */
final class PaytmAdaptersApiModule { public const PROVIDER_ID='paytm'; public const MODULE_ID='adapters'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
