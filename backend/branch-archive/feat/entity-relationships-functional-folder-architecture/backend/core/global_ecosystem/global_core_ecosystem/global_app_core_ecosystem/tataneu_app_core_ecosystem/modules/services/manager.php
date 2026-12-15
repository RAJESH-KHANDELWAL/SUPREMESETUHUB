<?php
/** services metadata manager for Tata Neu APP CORE. */
final class TataneuServicesCoreModule { public const PROVIDER_ID='tataneu'; public const MODULE_ID='services'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
