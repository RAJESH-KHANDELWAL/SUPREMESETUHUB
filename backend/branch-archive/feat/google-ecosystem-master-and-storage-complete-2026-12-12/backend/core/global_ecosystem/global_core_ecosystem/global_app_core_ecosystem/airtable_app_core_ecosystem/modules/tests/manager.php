<?php
/** tests metadata manager for Airtable APP CORE. */
final class AirtableTestsCoreModule { public const PROVIDER_ID='airtable'; public const MODULE_ID='tests'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
