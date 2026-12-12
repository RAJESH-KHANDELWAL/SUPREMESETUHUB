<?php
/** authentication metadata manager for Atlassian APP CORE. */
final class AtlassianAuthenticationCoreModule { public const PROVIDER_ID='atlassian'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
