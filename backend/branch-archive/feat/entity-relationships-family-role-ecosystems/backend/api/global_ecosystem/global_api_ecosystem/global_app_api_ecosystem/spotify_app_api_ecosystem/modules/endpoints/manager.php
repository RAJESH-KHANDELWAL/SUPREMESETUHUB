<?php
/** endpoints metadata manager for Spotify APP API. */
final class SpotifyEndpointsApiModule { public const PROVIDER_ID='spotify'; public const MODULE_ID='endpoints'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
