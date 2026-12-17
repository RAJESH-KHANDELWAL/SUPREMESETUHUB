<?php
/** providers metadata manager for UMANG APP API. */
final class UmangProvidersApiModule { public const PROVIDER_ID='umang'; public const MODULE_ID='providers'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
