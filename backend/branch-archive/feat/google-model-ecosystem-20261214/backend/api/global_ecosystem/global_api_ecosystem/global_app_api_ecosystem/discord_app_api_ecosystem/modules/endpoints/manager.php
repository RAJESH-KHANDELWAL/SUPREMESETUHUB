<?php
/** endpoints metadata manager for Discord APP API. */
final class DiscordEndpointsApiModule { public const PROVIDER_ID='discord'; public const MODULE_ID='endpoints'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
