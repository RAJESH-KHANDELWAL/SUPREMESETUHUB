<?php
/** authentication metadata manager for Xiaomi APP CORE. */
final class XiaomiAuthenticationCoreModule { public const PROVIDER_ID='xiaomi'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
