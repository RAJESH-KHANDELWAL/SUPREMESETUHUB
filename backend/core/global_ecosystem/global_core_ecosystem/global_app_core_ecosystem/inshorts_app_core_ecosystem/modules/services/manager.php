<?php
/** services metadata manager for Inshorts APP CORE. */
final class InshortsServicesCoreModule { public const PROVIDER_ID='inshorts'; public const MODULE_ID='services'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
