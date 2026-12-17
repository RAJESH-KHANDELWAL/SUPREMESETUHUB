<?php
/** clients metadata manager for Reddit APP API. */
final class RedditClientsApiModule { public const PROVIDER_ID='reddit'; public const MODULE_ID='clients'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
