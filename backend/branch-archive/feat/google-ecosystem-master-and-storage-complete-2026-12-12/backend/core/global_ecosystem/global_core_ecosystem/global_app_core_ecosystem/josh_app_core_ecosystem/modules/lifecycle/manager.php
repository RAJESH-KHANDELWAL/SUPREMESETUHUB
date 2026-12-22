<?php
/** lifecycle metadata manager for Josh APP CORE. */
final class JoshLifecycleCoreModule { public const PROVIDER_ID='josh'; public const MODULE_ID='lifecycle'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
