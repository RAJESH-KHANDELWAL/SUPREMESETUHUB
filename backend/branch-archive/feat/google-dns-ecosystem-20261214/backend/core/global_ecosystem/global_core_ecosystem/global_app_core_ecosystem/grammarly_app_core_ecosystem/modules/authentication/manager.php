<?php
/** authentication metadata manager for Grammarly APP CORE. */
final class GrammarlyAuthenticationCoreModule { public const PROVIDER_ID='grammarly'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
