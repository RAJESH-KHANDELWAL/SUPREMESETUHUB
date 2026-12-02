<?php
/** events metadata manager for Khatabook APP CORE. */
final class KhatabookEventsCoreModule { public const PROVIDER_ID='khatabook'; public const MODULE_ID='events'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
