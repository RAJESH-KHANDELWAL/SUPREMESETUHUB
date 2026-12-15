<?php
/** clients metadata manager for Jio APP API. */
final class JioClientsApiModule { public const PROVIDER_ID='jio'; public const MODULE_ID='clients'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
