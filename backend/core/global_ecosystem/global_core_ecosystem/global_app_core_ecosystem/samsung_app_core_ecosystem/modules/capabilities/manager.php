<?php
/** capabilities metadata manager for Samsung APP CORE. */
final class SamsungCapabilitiesCoreModule { public const PROVIDER_ID='samsung'; public const MODULE_ID='capabilities'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
