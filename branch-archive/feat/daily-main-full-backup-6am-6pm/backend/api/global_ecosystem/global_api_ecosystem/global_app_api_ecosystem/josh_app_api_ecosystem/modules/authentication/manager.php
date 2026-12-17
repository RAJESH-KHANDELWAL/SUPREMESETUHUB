<?php
/** authentication metadata manager for Josh APP API. */
final class JoshAuthenticationApiModule { public const PROVIDER_ID='josh'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
