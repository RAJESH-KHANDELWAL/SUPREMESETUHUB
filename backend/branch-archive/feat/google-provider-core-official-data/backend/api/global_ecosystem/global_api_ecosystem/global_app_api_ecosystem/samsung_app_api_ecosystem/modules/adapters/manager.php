<?php
/** adapters metadata manager for Samsung APP API. */
final class SamsungAdaptersApiModule { public const PROVIDER_ID='samsung'; public const MODULE_ID='adapters'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
