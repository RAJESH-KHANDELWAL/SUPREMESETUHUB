<?php
/** endpoints metadata manager for Pinterest APP API. */
final class PinterestEndpointsApiModule { public const PROVIDER_ID='pinterest'; public const MODULE_ID='endpoints'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
