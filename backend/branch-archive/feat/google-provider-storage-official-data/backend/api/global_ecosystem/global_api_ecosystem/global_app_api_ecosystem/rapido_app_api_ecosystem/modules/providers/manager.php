<?php
/** providers metadata manager for Rapido APP API. */
final class RapidoProvidersApiModule { public const PROVIDER_ID='rapido'; public const MODULE_ID='providers'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
