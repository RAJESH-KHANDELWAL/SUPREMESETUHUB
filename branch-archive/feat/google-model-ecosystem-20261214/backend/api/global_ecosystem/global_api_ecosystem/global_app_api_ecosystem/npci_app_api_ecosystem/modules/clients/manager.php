<?php
/** clients metadata manager for NPCI APP API. */
final class NpciClientsApiModule { public const PROVIDER_ID='npci'; public const MODULE_ID='clients'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
