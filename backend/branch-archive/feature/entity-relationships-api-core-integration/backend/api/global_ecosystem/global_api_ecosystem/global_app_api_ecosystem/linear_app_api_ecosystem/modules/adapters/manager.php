<?php
/** adapters metadata manager for Linear APP API. */
final class LinearAdaptersApiModule { public const PROVIDER_ID='linear'; public const MODULE_ID='adapters'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
