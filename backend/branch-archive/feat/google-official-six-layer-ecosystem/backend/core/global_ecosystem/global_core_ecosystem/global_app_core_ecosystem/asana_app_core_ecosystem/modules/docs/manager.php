<?php
/** docs metadata manager for Asana APP CORE. */
final class AsanaDocsCoreModule { public const PROVIDER_ID='asana'; public const MODULE_ID='docs'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
