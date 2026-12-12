<?php
/** services metadata manager for Tencent APP CORE. */
final class TencentServicesCoreModule { public const PROVIDER_ID='tencent'; public const MODULE_ID='services'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
