<?php
/** authentication metadata manager for Telegram APP CORE. */
final class TelegramAuthenticationCoreModule { public const PROVIDER_ID='telegram'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
