<?php
/** capabilities metadata manager for Discord APP CORE. */
final class DiscordCapabilitiesCoreModule { public const PROVIDER_ID='discord'; public const MODULE_ID='capabilities'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
