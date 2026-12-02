<?php
/** authentication metadata manager for monday.com APP CORE. */
final class MondayAuthenticationCoreModule { public const PROVIDER_ID='monday'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
