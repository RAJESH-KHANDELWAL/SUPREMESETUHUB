<?php
/** authentication metadata manager for GitLab APP CORE. */
final class GitlabAuthenticationCoreModule { public const PROVIDER_ID='gitlab'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
