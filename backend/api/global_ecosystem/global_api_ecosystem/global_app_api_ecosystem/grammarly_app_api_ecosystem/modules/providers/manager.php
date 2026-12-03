<?php
/** providers metadata manager for Grammarly APP API. */
final class GrammarlyProvidersApiModule { public const PROVIDER_ID='grammarly'; public const MODULE_ID='providers'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
