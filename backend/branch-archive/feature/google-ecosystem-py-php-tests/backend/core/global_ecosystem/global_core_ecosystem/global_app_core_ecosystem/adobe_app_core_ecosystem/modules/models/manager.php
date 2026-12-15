<?php
/** models metadata manager for Adobe APP CORE. */
final class AdobeModelsCoreModule { public const PROVIDER_ID='adobe'; public const MODULE_ID='models'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
