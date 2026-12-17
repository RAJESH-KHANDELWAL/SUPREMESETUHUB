<?php
/** docs metadata manager for Reddit APP CORE. */
final class RedditDocsCoreModule { public const PROVIDER_ID='reddit'; public const MODULE_ID='docs'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
