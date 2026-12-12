<?php
/** providers metadata manager for Xiaomi APP API. */
final class XiaomiProvidersApiModule { public const PROVIDER_ID='xiaomi'; public const MODULE_ID='providers'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
