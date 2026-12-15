<?php
/** security metadata manager for OpenAI APP CORE. */
final class OpenaiSecurityCoreModule { public const PROVIDER_ID='openai'; public const MODULE_ID='security'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
