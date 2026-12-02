<?php
/** services metadata manager for ByteDance APP CORE. */
final class BytedanceServicesCoreModule { public const PROVIDER_ID='bytedance'; public const MODULE_ID='services'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
