<?php
/** providers metadata manager for Dropbox APP API. */
final class DropboxProvidersApiModule { public const PROVIDER_ID='dropbox'; public const MODULE_ID='providers'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
