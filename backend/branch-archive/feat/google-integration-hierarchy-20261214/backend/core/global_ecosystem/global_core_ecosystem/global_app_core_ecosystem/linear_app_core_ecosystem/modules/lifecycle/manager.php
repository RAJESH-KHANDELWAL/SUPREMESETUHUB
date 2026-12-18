<?php
/** lifecycle metadata manager for Linear APP CORE. */
final class LinearLifecycleCoreModule { public const PROVIDER_ID='linear'; public const MODULE_ID='lifecycle'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
