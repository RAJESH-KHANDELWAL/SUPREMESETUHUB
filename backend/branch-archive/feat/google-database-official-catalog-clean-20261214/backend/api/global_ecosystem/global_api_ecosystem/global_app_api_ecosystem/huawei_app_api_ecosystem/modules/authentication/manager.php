<?php
/** authentication metadata manager for Huawei APP API. */
final class HuaweiAuthenticationApiModule { public const PROVIDER_ID='huawei'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
