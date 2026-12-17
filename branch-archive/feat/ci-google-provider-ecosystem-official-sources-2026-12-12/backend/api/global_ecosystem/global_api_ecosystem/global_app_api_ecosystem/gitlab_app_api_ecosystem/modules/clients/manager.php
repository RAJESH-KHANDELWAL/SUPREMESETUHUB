<?php
/** clients metadata manager for GitLab APP API. */
final class GitlabClientsApiModule { public const PROVIDER_ID='gitlab'; public const MODULE_ID='clients'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
