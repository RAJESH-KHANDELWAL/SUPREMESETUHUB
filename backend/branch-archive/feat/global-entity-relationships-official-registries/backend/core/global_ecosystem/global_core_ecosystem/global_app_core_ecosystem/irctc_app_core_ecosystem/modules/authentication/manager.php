<?php
/** authentication metadata manager for IRCTC APP CORE. */
final class IrctcAuthenticationCoreModule { public const PROVIDER_ID='irctc'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
