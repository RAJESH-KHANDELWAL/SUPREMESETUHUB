<?php
/** authentication metadata manager for Huawei AppGallery APP CORE. */
final class HuaweiAppgalleryAuthenticationCoreModule { public const PROVIDER_ID='huawei_appgallery'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
