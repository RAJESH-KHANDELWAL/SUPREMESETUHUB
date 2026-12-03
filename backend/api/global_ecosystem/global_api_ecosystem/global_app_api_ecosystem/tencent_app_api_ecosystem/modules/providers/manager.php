<?php
/** providers metadata manager for Tencent APP API. */
final class TencentProvidersApiModule { public const PROVIDER_ID='tencent'; public const MODULE_ID='providers'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
