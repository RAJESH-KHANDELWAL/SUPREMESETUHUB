<?php
/** docs metadata manager for Google APP CORE. */
final class GoogleDocsCoreModule { public const PROVIDER_ID='google'; public const MODULE_ID='docs'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
