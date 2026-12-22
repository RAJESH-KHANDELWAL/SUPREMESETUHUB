<?php
/** capabilities metadata manager for IRCTC APP CORE. */
final class IrctcCapabilitiesCoreModule { public const PROVIDER_ID='irctc'; public const MODULE_ID='capabilities'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
