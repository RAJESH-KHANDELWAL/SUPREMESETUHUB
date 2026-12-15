<?php
/** endpoints metadata manager for Sarvam AI APP API. */
final class SarvamEndpointsApiModule { public const PROVIDER_ID='sarvam'; public const MODULE_ID='endpoints'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
