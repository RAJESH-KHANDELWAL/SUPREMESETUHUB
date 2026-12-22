<?php
/** webhooks metadata manager for Sarvam AI APP API. */
final class SarvamWebhooksApiModule { public const PROVIDER_ID='sarvam'; public const MODULE_ID='webhooks'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
