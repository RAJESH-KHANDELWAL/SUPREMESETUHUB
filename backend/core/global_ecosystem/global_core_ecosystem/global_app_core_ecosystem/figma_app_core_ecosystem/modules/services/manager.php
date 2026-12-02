<?php
/** services metadata manager for Figma APP CORE. */
final class FigmaServicesCoreModule { public const PROVIDER_ID='figma'; public const MODULE_ID='services'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
