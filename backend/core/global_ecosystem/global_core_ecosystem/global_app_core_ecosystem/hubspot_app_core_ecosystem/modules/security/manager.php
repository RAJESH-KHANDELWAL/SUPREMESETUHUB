<?php
/** security metadata manager for HubSpot APP CORE. */
final class HubspotSecurityCoreModule { public const PROVIDER_ID='hubspot'; public const MODULE_ID='security'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
