<?php
/** providers metadata manager for Zoho APP API. */
final class ZohoProvidersApiModule { public const PROVIDER_ID='zoho'; public const MODULE_ID='providers'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
