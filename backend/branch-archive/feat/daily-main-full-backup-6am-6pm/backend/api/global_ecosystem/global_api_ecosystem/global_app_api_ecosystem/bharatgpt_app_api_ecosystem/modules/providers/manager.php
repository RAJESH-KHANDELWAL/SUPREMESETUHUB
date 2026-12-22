<?php
/** providers metadata manager for BharatGPT APP API. */
final class BharatgptProvidersApiModule { public const PROVIDER_ID='bharatgpt'; public const MODULE_ID='providers'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
