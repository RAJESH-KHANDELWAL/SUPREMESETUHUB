<?php
/** providers metadata manager for Figma APP API. */
final class FigmaProvidersApiModule { public const PROVIDER_ID='figma'; public const MODULE_ID='providers'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
