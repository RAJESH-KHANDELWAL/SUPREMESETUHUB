<?php
/** authentication metadata manager for Slack APP API. */
final class SlackAuthenticationApiModule { public const PROVIDER_ID='slack'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
