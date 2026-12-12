<?php
/** providers metadata manager for Atlassian APP API. */
final class AtlassianProvidersApiModule { public const PROVIDER_ID='atlassian'; public const MODULE_ID='providers'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
