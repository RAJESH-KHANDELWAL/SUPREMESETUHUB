<?php
/** capabilities metadata manager for DigiLocker APP CORE. */
final class DigilockerCapabilitiesCoreModule { public const PROVIDER_ID='digilocker'; public const MODULE_ID='capabilities'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
