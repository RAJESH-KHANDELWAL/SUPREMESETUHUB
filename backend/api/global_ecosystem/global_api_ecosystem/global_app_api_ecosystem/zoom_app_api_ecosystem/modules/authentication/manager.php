<?php
/** authentication metadata manager for Zoom APP API. */
final class ZoomAuthenticationApiModule { public const PROVIDER_ID='zoom'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
