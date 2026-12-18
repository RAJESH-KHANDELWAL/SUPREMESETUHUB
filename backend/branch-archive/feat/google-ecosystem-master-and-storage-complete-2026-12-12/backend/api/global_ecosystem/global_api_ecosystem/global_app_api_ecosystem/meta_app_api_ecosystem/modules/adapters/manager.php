<?php
/** adapters metadata manager for Meta APP API. */
final class MetaAdaptersApiModule { public const PROVIDER_ID='meta'; public const MODULE_ID='adapters'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
