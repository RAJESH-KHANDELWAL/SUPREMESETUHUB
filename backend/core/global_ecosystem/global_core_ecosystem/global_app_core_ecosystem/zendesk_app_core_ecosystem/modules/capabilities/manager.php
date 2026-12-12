<?php
/** capabilities metadata manager for Zendesk APP CORE. */
final class ZendeskCapabilitiesCoreModule { public const PROVIDER_ID='zendesk'; public const MODULE_ID='capabilities'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
