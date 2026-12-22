<?php
/** authentication metadata manager for Zendesk APP CORE. */
final class ZendeskAuthenticationCoreModule { public const PROVIDER_ID='zendesk'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
