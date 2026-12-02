<?php
/** tests metadata manager for Slack APP CORE. */
final class SlackTestsCoreModule { public const PROVIDER_ID='slack'; public const MODULE_ID='tests'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
