<?php
/** adapters metadata manager for Pinterest APP API. */
final class PinterestAdaptersApiModule { public const PROVIDER_ID='pinterest'; public const MODULE_ID='adapters'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
