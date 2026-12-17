<?php
/** webhooks metadata manager for UMANG APP API. */
final class UmangWebhooksApiModule { public const PROVIDER_ID='umang'; public const MODULE_ID='webhooks'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
