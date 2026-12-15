<?php
/** schemas metadata manager for Pinterest APP API. */
final class PinterestSchemasApiModule { public const PROVIDER_ID='pinterest'; public const MODULE_ID='schemas'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
