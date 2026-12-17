<?php
/** services metadata manager for Krutrim APP CORE. */
final class KrutrimServicesCoreModule { public const PROVIDER_ID='krutrim'; public const MODULE_ID='services'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
