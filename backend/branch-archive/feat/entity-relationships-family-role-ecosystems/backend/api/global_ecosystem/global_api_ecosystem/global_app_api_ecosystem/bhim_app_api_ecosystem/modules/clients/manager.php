<?php
/** clients metadata manager for BHIM APP API. */
final class BhimClientsApiModule { public const PROVIDER_ID='bhim'; public const MODULE_ID='clients'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
