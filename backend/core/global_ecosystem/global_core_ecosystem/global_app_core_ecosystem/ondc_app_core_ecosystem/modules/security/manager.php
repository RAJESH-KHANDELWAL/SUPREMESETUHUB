<?php
/** security metadata manager for ONDC APP CORE. */
final class OndcSecurityCoreModule { public const PROVIDER_ID='ondc'; public const MODULE_ID='security'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
