<?php
/** services metadata manager for Salesforce APP CORE. */
final class SalesforceServicesCoreModule { public const PROVIDER_ID='salesforce'; public const MODULE_ID='services'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
