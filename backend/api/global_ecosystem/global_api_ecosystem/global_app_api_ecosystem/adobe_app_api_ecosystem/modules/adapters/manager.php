<?php
/** adapters metadata manager for Adobe APP API. */
final class AdobeAdaptersApiModule { public const PROVIDER_ID='adobe'; public const MODULE_ID='adapters'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
