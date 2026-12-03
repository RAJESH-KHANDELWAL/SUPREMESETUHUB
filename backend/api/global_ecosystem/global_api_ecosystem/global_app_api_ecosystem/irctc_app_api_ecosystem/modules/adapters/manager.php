<?php
/** adapters metadata manager for IRCTC APP API. */
final class IrctcAdaptersApiModule { public const PROVIDER_ID='irctc'; public const MODULE_ID='adapters'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
