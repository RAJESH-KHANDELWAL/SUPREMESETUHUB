<?php
/** services metadata manager for Jio APP CORE. */
final class JioServicesCoreModule { public const PROVIDER_ID='jio'; public const MODULE_ID='services'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
