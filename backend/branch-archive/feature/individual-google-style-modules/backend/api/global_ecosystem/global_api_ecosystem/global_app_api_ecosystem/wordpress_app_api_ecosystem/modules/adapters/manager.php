<?php
/** adapters metadata manager for WordPress APP API. */
final class WordpressAdaptersApiModule { public const PROVIDER_ID='wordpress'; public const MODULE_ID='adapters'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
