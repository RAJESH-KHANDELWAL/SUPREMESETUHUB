<?php
/** clients metadata manager for Huawei AppGallery APP API. */
final class HuaweiAppgalleryClientsApiModule { public const PROVIDER_ID='huawei_appgallery'; public const MODULE_ID='clients'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
