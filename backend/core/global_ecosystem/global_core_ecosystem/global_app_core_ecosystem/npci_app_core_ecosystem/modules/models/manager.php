<?php
/** models metadata manager for NPCI APP CORE. */
final class NpciModelsCoreModule { public const PROVIDER_ID='npci'; public const MODULE_ID='models'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
