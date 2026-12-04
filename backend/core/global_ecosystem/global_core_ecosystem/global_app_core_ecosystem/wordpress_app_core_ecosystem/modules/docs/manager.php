<?php
/** docs metadata manager for WordPress APP CORE. */
final class WordpressDocsCoreModule { public const PROVIDER_ID='wordpress'; public const MODULE_ID='docs'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
