<?php
/** models metadata manager for Signal APP CORE. */
final class SignalModelsCoreModule { public const PROVIDER_ID='signal'; public const MODULE_ID='models'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
