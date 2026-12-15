<?php
/** tests metadata manager for Signal APP CORE. */
final class SignalTestsCoreModule { public const PROVIDER_ID='signal'; public const MODULE_ID='tests'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
