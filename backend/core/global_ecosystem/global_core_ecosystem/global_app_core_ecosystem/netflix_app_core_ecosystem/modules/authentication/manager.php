<?php
/** authentication metadata manager for Netflix APP CORE. */
final class NetflixAuthenticationCoreModule { public const PROVIDER_ID='netflix'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
