<?php
/** authentication metadata manager for Dropbox APP CORE. */
final class DropboxAuthenticationCoreModule { public const PROVIDER_ID='dropbox'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
