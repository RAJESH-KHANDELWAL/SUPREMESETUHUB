<?php
/** schemas metadata manager for Alibaba APP CORE. */
final class AlibabaSchemasCoreModule { public const PROVIDER_ID='alibaba'; public const MODULE_ID='schemas'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
