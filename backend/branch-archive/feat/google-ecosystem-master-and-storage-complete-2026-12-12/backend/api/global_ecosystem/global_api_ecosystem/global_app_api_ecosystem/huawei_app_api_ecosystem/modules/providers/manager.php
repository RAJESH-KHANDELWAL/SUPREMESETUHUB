<?php
/** providers metadata manager for Huawei APP API. */
final class HuaweiProvidersApiModule { public const PROVIDER_ID='huawei'; public const MODULE_ID='providers'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
