<?php
/** authentication metadata manager for Salesforce APP API. */
final class SalesforceAuthenticationApiModule { public const PROVIDER_ID='salesforce'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
