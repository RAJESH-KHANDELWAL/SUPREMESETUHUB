<?php
/** clients metadata manager for Inshorts APP API. */
final class InshortsClientsApiModule { public const PROVIDER_ID='inshorts'; public const MODULE_ID='clients'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
