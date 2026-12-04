<?php
/** authentication metadata manager for Swiggy APP API. */
final class SwiggyAuthenticationApiModule { public const PROVIDER_ID='swiggy'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
