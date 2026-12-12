<?php
/** providers metadata manager for ShareChat APP API. */
final class SharechatProvidersApiModule { public const PROVIDER_ID='sharechat'; public const MODULE_ID='providers'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
