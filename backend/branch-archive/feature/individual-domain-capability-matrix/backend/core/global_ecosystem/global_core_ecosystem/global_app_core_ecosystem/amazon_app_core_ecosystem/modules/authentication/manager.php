<?php
/** authentication metadata manager for Amazon APP CORE. */
final class AmazonAuthenticationCoreModule { public const PROVIDER_ID='amazon'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
