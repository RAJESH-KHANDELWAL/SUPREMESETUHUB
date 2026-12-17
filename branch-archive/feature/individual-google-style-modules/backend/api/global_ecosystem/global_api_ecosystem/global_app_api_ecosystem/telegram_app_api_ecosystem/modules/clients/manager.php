<?php
/** clients metadata manager for Telegram APP API. */
final class TelegramClientsApiModule { public const PROVIDER_ID='telegram'; public const MODULE_ID='clients'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
