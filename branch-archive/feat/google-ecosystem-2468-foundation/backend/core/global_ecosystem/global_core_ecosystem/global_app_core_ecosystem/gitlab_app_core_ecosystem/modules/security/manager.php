<?php
/** security metadata manager for GitLab APP CORE. */
final class GitlabSecurityCoreModule { public const PROVIDER_ID='gitlab'; public const MODULE_ID='security'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
