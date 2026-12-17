<?php
/** adapters metadata manager for Google APP API. */
final class GoogleAdaptersApiModule { public const PROVIDER_ID='google'; public const MODULE_ID='adapters'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
