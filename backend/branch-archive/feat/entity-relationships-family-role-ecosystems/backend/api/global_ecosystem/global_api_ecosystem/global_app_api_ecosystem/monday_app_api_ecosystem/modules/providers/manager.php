<?php
/** providers metadata manager for monday.com APP API. */
final class MondayProvidersApiModule { public const PROVIDER_ID='monday'; public const MODULE_ID='providers'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
