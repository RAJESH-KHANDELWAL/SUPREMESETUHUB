<?php
/** providers metadata manager for Telegram APP API. */
final class TelegramProvidersApiModule { public const PROVIDER_ID='telegram'; public const MODULE_ID='providers'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
