<?php
/** events metadata manager for Huawei AppGallery APP CORE. */
final class HuaweiAppgalleryEventsCoreModule { public const PROVIDER_ID='huawei_appgallery'; public const MODULE_ID='events'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
