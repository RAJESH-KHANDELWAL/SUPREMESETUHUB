<?php
/** webhooks metadata manager for Stripe APP API. */
final class StripeWebhooksApiModule { public const PROVIDER_ID='stripe'; public const MODULE_ID='webhooks'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
