<?php
/** models metadata manager for Huawei AppGallery APP CORE. */
final class HuaweiAppgalleryModelsCoreModule { public const PROVIDER_ID='huawei_appgallery'; public const MODULE_ID='models'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
