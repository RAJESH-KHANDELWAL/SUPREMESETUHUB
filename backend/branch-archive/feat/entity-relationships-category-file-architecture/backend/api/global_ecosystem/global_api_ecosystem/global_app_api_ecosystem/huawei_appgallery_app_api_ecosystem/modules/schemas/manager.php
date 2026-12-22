<?php
/** schemas metadata manager for Huawei AppGallery APP API. */
final class HuaweiAppgallerySchemasApiModule { public const PROVIDER_ID='huawei_appgallery'; public const MODULE_ID='schemas'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
