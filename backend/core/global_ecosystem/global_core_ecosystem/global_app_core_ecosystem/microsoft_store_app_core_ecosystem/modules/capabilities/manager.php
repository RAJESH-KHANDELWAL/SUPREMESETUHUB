<?php
/** capabilities metadata manager for Microsoft Store APP CORE. */
final class MicrosoftStoreCapabilitiesCoreModule { public const PROVIDER_ID='microsoft_store'; public const MODULE_ID='capabilities'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
