<?php
/** authentication metadata manager for Canva APP API. */
final class CanvaAuthenticationApiModule { public const PROVIDER_ID='canva'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
