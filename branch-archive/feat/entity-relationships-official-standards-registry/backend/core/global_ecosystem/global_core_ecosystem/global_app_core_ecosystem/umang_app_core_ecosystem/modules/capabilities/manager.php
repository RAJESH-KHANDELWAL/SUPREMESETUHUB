<?php
/** capabilities metadata manager for UMANG APP CORE. */
final class UmangCapabilitiesCoreModule { public const PROVIDER_ID='umang'; public const MODULE_ID='capabilities'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
