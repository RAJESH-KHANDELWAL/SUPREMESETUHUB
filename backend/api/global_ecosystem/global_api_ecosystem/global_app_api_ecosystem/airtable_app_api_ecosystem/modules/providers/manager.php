<?php
/** providers metadata manager for Airtable APP API. */
final class AirtableProvidersApiModule { public const PROVIDER_ID='airtable'; public const MODULE_ID='providers'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
