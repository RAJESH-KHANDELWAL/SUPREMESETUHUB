<?php
/** authentication metadata manager for Miro APP CORE. */
final class MiroAuthenticationCoreModule { public const PROVIDER_ID='miro'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
