<?php
/** endpoints metadata manager for Asana APP API. */
final class AsanaEndpointsApiModule { public const PROVIDER_ID='asana'; public const MODULE_ID='endpoints'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
