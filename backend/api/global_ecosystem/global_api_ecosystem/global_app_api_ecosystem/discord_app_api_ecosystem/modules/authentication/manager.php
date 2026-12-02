<?php
/** authentication metadata manager for Discord APP API. */
final class DiscordAuthenticationApiModule { public const PROVIDER_ID='discord'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
