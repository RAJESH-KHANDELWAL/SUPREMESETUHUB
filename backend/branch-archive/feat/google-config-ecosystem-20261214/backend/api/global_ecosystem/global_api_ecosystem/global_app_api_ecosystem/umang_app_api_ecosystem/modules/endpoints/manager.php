<?php
/** endpoints metadata manager for UMANG APP API. */
final class UmangEndpointsApiModule { public const PROVIDER_ID='umang'; public const MODULE_ID='endpoints'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
