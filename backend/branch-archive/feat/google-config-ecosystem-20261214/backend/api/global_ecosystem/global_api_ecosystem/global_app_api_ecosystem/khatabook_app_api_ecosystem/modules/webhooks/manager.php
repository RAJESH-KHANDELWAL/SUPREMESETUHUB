<?php
/** webhooks metadata manager for Khatabook APP API. */
final class KhatabookWebhooksApiModule { public const PROVIDER_ID='khatabook'; public const MODULE_ID='webhooks'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
