<?php
/** security metadata manager for Tencent APP CORE. */
final class TencentSecurityCoreModule { public const PROVIDER_ID='tencent'; public const MODULE_ID='security'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
