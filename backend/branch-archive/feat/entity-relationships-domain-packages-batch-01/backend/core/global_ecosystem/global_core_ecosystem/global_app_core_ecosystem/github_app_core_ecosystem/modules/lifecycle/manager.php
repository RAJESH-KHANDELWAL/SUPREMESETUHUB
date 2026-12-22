<?php
/** lifecycle metadata manager for GitHub APP CORE. */
final class GithubLifecycleCoreModule { public const PROVIDER_ID='github'; public const MODULE_ID='lifecycle'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
