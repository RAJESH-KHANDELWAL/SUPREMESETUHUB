<?php
/** adapters metadata manager for Signal APP API. */
final class SignalAdaptersApiModule { public const PROVIDER_ID='signal'; public const MODULE_ID='adapters'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
