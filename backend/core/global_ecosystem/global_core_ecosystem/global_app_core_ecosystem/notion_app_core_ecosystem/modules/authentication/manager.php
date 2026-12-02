<?php
/** authentication metadata manager for Notion APP CORE. */
final class NotionAuthenticationCoreModule { public const PROVIDER_ID='notion'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
