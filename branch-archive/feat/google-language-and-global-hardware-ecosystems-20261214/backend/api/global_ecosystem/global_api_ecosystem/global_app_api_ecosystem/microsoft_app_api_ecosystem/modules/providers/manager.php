<?php
/** providers metadata manager for Microsoft APP API. */
final class MicrosoftProvidersApiModule { public const PROVIDER_ID='microsoft'; public const MODULE_ID='providers'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
