<?php
/** authentication metadata manager for DigiLocker APP API. */
final class DigilockerAuthenticationApiModule { public const PROVIDER_ID='digilocker'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
