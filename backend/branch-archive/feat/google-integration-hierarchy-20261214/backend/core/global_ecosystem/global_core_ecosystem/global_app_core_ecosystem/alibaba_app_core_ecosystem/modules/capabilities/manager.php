<?php
/** capabilities metadata manager for Alibaba APP CORE. */
final class AlibabaCapabilitiesCoreModule { public const PROVIDER_ID='alibaba'; public const MODULE_ID='capabilities'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
