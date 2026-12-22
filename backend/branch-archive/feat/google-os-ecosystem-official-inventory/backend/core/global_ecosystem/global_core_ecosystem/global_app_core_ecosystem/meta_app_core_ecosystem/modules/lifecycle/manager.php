<?php
/** lifecycle metadata manager for Meta APP CORE. */
final class MetaLifecycleCoreModule { public const PROVIDER_ID='meta'; public const MODULE_ID='lifecycle'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
