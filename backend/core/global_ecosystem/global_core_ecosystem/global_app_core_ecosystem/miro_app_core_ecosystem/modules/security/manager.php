<?php
/** security metadata manager for Miro APP CORE. */
final class MiroSecurityCoreModule { public const PROVIDER_ID='miro'; public const MODULE_ID='security'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
