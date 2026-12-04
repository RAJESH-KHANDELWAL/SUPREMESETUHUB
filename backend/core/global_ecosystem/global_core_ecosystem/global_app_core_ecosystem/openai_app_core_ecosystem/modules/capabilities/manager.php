<?php
/** capabilities metadata manager for OpenAI APP CORE. */
final class OpenaiCapabilitiesCoreModule { public const PROVIDER_ID='openai'; public const MODULE_ID='capabilities'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
