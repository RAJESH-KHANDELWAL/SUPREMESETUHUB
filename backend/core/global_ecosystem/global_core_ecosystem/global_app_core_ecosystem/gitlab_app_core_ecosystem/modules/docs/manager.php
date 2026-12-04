<?php
/** docs metadata manager for GitLab APP CORE. */
final class GitlabDocsCoreModule { public const PROVIDER_ID='gitlab'; public const MODULE_ID='docs'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
