<?php
/** capabilities metadata manager for Huawei APP CORE. */
final class HuaweiCapabilitiesCoreModule { public const PROVIDER_ID='huawei'; public const MODULE_ID='capabilities'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
