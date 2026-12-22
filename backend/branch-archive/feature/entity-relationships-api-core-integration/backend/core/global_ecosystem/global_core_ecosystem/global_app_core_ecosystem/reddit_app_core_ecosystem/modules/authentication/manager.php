<?php
/** authentication metadata manager for Reddit APP CORE. */
final class RedditAuthenticationCoreModule { public const PROVIDER_ID='reddit'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
