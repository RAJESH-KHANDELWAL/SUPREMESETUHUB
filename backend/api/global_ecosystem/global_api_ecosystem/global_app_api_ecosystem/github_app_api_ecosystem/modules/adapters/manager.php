<?php
/** adapters metadata manager for GitHub APP API. */
final class GithubAdaptersApiModule { public const PROVIDER_ID='github'; public const MODULE_ID='adapters'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
