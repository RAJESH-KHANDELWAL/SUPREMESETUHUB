<?php
/** models metadata manager for Pinterest APP CORE. */
final class PinterestModelsCoreModule { public const PROVIDER_ID='pinterest'; public const MODULE_ID='models'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
