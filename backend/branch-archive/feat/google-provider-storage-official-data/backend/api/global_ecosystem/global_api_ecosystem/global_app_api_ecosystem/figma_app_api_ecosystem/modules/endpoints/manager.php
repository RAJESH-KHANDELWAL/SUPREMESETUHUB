<?php
/** endpoints metadata manager for Figma APP API. */
final class FigmaEndpointsApiModule { public const PROVIDER_ID='figma'; public const MODULE_ID='endpoints'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
