<?php
/** adapters metadata manager for Inshorts APP API. */
final class InshortsAdaptersApiModule { public const PROVIDER_ID='inshorts'; public const MODULE_ID='adapters'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
