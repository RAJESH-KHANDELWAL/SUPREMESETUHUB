<?php
/** adapters metadata manager for Microsoft APP API. */
final class MicrosoftAdaptersApiModule { public const PROVIDER_ID='microsoft'; public const MODULE_ID='adapters'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
