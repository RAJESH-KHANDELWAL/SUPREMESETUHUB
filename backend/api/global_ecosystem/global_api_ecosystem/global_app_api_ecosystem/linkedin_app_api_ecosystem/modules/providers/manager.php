<?php
/** providers metadata manager for LinkedIn APP API. */
final class LinkedinProvidersApiModule { public const PROVIDER_ID='linkedin'; public const MODULE_ID='providers'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
