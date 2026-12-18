<?php
/** endpoints metadata manager for Ola APP API. */
final class OlaEndpointsApiModule { public const PROVIDER_ID='ola'; public const MODULE_ID='endpoints'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
