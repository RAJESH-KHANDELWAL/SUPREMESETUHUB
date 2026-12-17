<?php
/** endpoints metadata manager for Moj APP API. */
final class MojEndpointsApiModule { public const PROVIDER_ID='moj'; public const MODULE_ID='endpoints'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
