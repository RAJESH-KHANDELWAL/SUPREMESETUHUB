<?php
/** adapters metadata manager for Wix APP API. */
final class WixAdaptersApiModule { public const PROVIDER_ID='wix'; public const MODULE_ID='adapters'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
