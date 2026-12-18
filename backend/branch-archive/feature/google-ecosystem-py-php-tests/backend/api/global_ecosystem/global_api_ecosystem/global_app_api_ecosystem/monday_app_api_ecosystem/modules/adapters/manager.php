<?php
/** adapters metadata manager for monday.com APP API. */
final class MondayAdaptersApiModule { public const PROVIDER_ID='monday'; public const MODULE_ID='adapters'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
