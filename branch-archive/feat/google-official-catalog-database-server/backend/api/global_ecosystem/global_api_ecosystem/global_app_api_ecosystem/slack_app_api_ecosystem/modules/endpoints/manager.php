<?php
/** endpoints metadata manager for Slack APP API. */
final class SlackEndpointsApiModule { public const PROVIDER_ID='slack'; public const MODULE_ID='endpoints'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
