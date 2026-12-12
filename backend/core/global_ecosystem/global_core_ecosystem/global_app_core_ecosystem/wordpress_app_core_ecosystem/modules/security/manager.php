<?php
/** security metadata manager for WordPress APP CORE. */
final class WordpressSecurityCoreModule { public const PROVIDER_ID='wordpress'; public const MODULE_ID='security'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
