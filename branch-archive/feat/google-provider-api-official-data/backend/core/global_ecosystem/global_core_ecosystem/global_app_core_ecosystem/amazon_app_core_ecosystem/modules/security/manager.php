<?php
/** security metadata manager for Amazon APP CORE. */
final class AmazonSecurityCoreModule { public const PROVIDER_ID='amazon'; public const MODULE_ID='security'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
