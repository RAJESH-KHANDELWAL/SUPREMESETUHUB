<?php
/** endpoints metadata manager for Tata Neu APP API. */
final class TataneuEndpointsApiModule { public const PROVIDER_ID='tataneu'; public const MODULE_ID='endpoints'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
