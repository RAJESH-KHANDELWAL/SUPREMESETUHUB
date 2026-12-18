<?php
/** models metadata manager for Airtable APP CORE. */
final class AirtableModelsCoreModule { public const PROVIDER_ID='airtable'; public const MODULE_ID='models'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
