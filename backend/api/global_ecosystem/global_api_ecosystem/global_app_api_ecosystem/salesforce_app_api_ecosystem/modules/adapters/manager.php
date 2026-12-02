<?php
/** adapters metadata manager for Salesforce APP API. */
final class SalesforceAdaptersApiModule { public const PROVIDER_ID='salesforce'; public const MODULE_ID='adapters'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
