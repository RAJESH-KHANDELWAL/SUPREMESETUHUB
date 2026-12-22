<?php
/** models metadata manager for Tata Neu APP CORE. */
final class TataneuModelsCoreModule { public const PROVIDER_ID='tataneu'; public const MODULE_ID='models'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
