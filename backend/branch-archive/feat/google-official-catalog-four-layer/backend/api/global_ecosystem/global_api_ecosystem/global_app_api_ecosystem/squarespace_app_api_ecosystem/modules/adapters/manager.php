<?php
/** adapters metadata manager for Squarespace APP API. */
final class SquarespaceAdaptersApiModule { public const PROVIDER_ID='squarespace'; public const MODULE_ID='adapters'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
