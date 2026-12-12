<?php
/** endpoints metadata manager for Zoho APP API. */
final class ZohoEndpointsApiModule { public const PROVIDER_ID='zoho'; public const MODULE_ID='endpoints'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
