<?php
/** endpoints metadata manager for Amazon APP API. */
final class AmazonEndpointsApiModule { public const PROVIDER_ID='amazon'; public const MODULE_ID='endpoints'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
