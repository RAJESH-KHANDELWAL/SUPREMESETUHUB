<?php
/** providers metadata manager for Salesforce APP API. */
final class SalesforceProvidersApiModule { public const PROVIDER_ID='salesforce'; public const MODULE_ID='providers'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
