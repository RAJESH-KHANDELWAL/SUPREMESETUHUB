<?php
/** tests metadata manager for Galaxy Store APP CORE. */
final class SamsungGalaxyStoreTestsCoreModule { public const PROVIDER_ID='samsung_galaxy_store'; public const MODULE_ID='tests'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
