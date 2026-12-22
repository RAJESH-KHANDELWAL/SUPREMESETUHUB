<?php
/** clients metadata manager for Baidu APP API. */
final class BaiduClientsApiModule { public const PROVIDER_ID='baidu'; public const MODULE_ID='clients'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
