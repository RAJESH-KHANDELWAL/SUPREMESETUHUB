<?php
/** webhooks metadata manager for BharatPe APP API. */
final class BharatpeWebhooksApiModule { public const PROVIDER_ID='bharatpe'; public const MODULE_ID='webhooks'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
