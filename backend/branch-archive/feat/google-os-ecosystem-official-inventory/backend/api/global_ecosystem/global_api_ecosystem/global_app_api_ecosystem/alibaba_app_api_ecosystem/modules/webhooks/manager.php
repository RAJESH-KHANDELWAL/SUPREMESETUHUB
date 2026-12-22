<?php
/** webhooks metadata manager for Alibaba APP API. */
final class AlibabaWebhooksApiModule { public const PROVIDER_ID='alibaba'; public const MODULE_ID='webhooks'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
