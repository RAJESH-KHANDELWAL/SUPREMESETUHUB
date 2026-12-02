<?php
/** endpoints metadata manager for Notion APP API. */
final class NotionEndpointsApiModule { public const PROVIDER_ID='notion'; public const MODULE_ID='endpoints'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
