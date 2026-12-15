<?php
/** authentication metadata manager for UMANG APP CORE. */
final class UmangAuthenticationCoreModule { public const PROVIDER_ID='umang'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
