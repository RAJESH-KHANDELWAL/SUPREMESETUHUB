<?php
/** authentication metadata manager for ByteDance APP API. */
final class BytedanceAuthenticationApiModule { public const PROVIDER_ID='bytedance'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
