<?php
/** tests metadata manager for Notion APP CORE. */
final class NotionTestsCoreModule { public const PROVIDER_ID='notion'; public const MODULE_ID='tests'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
