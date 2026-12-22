<?php
/** endpoints metadata manager for Zoom APP API. */
final class ZoomEndpointsApiModule { public const PROVIDER_ID='zoom'; public const MODULE_ID='endpoints'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
