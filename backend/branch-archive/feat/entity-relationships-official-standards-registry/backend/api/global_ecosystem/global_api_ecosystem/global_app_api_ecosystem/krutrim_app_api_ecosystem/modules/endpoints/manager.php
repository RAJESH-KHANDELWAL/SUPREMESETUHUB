<?php
/** endpoints metadata manager for Krutrim APP API. */
final class KrutrimEndpointsApiModule { public const PROVIDER_ID='krutrim'; public const MODULE_ID='endpoints'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
