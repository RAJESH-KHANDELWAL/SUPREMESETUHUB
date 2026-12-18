<?php
/** schemas metadata manager for Notion APP CORE. */
final class NotionSchemasCoreModule { public const PROVIDER_ID='notion'; public const MODULE_ID='schemas'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
