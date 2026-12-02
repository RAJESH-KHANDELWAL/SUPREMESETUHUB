<?php
/** adapters metadata manager for Krutrim APP API. */
final class KrutrimAdaptersApiModule { public const PROVIDER_ID='krutrim'; public const MODULE_ID='adapters'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
