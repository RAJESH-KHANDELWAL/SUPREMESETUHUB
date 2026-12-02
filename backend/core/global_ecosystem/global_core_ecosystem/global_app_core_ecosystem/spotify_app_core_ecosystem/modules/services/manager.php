<?php
/** services metadata manager for Spotify APP CORE. */
final class SpotifyServicesCoreModule { public const PROVIDER_ID='spotify'; public const MODULE_ID='services'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
