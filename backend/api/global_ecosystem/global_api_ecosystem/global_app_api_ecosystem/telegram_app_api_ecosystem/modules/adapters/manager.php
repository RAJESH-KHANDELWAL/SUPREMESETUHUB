<?php
/** adapters metadata manager for Telegram APP API. */
final class TelegramAdaptersApiModule { public const PROVIDER_ID='telegram'; public const MODULE_ID='adapters'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
