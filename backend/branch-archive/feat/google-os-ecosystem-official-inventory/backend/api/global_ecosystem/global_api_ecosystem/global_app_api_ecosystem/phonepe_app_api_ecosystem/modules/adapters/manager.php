<?php
/** adapters metadata manager for PhonePe APP API. */
final class PhonepeAdaptersApiModule { public const PROVIDER_ID='phonepe'; public const MODULE_ID='adapters'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
