<?php
/** authentication metadata manager for GitHub APP API. */
final class GithubAuthenticationApiModule { public const PROVIDER_ID='github'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
