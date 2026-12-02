<?php
/** endpoints metadata manager for Netflix APP API. */
final class NetflixEndpointsApiModule { public const PROVIDER_ID='netflix'; public const MODULE_ID='endpoints'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
