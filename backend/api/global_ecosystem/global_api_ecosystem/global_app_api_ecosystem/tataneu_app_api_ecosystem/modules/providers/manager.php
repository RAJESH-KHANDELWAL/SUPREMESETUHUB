<?php
/** providers metadata manager for Tata Neu APP API. */
final class TataneuProvidersApiModule { public const PROVIDER_ID='tataneu'; public const MODULE_ID='providers'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
