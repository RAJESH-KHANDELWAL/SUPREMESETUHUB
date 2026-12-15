<?php
/** lifecycle metadata manager for Google APP CORE. */
final class GoogleLifecycleCoreModule { public const PROVIDER_ID='google'; public const MODULE_ID='lifecycle'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
