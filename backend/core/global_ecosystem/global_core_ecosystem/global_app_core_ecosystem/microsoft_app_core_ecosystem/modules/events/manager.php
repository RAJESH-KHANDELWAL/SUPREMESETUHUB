<?php
/** events metadata manager for Microsoft APP CORE. */
final class MicrosoftEventsCoreModule { public const PROVIDER_ID='microsoft'; public const MODULE_ID='events'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
