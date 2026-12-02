<?php
/** endpoints metadata manager for Galaxy Store APP API. */
final class SamsungGalaxyStoreEndpointsApiModule { public const PROVIDER_ID='samsung_galaxy_store'; public const MODULE_ID='endpoints'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
