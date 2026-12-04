<?php
/** clients metadata manager for BharatGPT APP API. */
final class BharatgptClientsApiModule { public const PROVIDER_ID='bharatgpt'; public const MODULE_ID='clients'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
