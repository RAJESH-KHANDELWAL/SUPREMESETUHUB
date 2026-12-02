<?php
/** endpoints metadata manager for WordPress APP API. */
final class WordpressEndpointsApiModule { public const PROVIDER_ID='wordpress'; public const MODULE_ID='endpoints'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
