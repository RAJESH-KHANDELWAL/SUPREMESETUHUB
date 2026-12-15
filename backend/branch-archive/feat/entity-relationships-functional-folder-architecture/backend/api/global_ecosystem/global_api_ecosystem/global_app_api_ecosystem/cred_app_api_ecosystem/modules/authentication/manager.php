<?php
/** authentication metadata manager for CRED APP API. */
final class CredAuthenticationApiModule { public const PROVIDER_ID='cred'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
