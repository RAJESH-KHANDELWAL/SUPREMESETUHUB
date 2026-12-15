<?php
/** schemas metadata manager for HubSpot APP CORE. */
final class HubspotSchemasCoreModule { public const PROVIDER_ID='hubspot'; public const MODULE_ID='schemas'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
