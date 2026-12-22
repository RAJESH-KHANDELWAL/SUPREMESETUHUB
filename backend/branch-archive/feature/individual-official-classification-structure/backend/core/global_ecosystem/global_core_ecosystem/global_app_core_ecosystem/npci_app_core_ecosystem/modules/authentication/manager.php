<?php
/** authentication metadata manager for NPCI APP CORE. */
final class NpciAuthenticationCoreModule { public const PROVIDER_ID='npci'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
