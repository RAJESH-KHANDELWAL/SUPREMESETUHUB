<?php
/** endpoints metadata manager for NPCI APP API. */
final class NpciEndpointsApiModule { public const PROVIDER_ID='npci'; public const MODULE_ID='endpoints'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
