<?php
/** services metadata manager for Rapido APP CORE. */
final class RapidoServicesCoreModule { public const PROVIDER_ID='rapido'; public const MODULE_ID='services'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
