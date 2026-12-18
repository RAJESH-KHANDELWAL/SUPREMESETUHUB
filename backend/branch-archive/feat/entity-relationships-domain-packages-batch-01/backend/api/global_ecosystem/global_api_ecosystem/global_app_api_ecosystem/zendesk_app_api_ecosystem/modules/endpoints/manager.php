<?php
/** endpoints metadata manager for Zendesk APP API. */
final class ZendeskEndpointsApiModule { public const PROVIDER_ID='zendesk'; public const MODULE_ID='endpoints'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
