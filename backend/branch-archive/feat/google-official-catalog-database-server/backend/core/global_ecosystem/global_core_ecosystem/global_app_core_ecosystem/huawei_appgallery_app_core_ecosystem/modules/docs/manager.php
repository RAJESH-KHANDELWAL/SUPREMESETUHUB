<?php
/** docs metadata manager for Huawei AppGallery APP CORE. */
final class HuaweiAppgalleryDocsCoreModule { public const PROVIDER_ID='huawei_appgallery'; public const MODULE_ID='docs'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
