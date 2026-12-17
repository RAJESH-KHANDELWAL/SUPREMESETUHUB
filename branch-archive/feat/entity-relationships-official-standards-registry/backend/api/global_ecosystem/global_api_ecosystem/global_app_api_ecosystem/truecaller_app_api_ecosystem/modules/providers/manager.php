<?php
/** providers metadata manager for Truecaller APP API. */
final class TruecallerProvidersApiModule { public const PROVIDER_ID='truecaller'; public const MODULE_ID='providers'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
