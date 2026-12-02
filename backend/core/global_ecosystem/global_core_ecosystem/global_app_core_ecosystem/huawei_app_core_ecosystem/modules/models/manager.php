<?php
/** models metadata manager for Huawei APP CORE. */
final class HuaweiModelsCoreModule { public const PROVIDER_ID='huawei'; public const MODULE_ID='models'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
