<?php
/** security metadata manager for Zoom APP CORE. */
final class ZoomSecurityCoreModule { public const PROVIDER_ID='zoom'; public const MODULE_ID='security'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
