<?php
/** providers metadata manager for ByteDance APP API. */
final class BytedanceProvidersApiModule { public const PROVIDER_ID='bytedance'; public const MODULE_ID='providers'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
