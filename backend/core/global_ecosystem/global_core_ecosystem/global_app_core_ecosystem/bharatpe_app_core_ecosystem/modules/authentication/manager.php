<?php
/** authentication metadata manager for BharatPe APP CORE. */
final class BharatpeAuthenticationCoreModule { public const PROVIDER_ID='bharatpe'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
