<?php
/** schemas metadata manager for OpenAI APP API. */
final class OpenaiSchemasApiModule { public const PROVIDER_ID='openai'; public const MODULE_ID='schemas'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
