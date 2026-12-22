<?php
/** services metadata manager for ShareChat APP CORE. */
final class SharechatServicesCoreModule { public const PROVIDER_ID='sharechat'; public const MODULE_ID='services'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
