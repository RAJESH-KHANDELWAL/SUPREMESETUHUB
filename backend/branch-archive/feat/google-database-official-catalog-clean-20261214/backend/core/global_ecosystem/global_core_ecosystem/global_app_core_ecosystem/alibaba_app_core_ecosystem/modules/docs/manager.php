<?php
/** docs metadata manager for Alibaba APP CORE. */
final class AlibabaDocsCoreModule { public const PROVIDER_ID='alibaba'; public const MODULE_ID='docs'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
