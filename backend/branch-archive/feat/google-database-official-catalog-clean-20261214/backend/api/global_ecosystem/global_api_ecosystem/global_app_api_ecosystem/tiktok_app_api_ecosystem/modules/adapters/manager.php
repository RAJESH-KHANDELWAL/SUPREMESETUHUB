<?php
/** adapters metadata manager for TikTok APP API. */
final class TiktokAdaptersApiModule { public const PROVIDER_ID='tiktok'; public const MODULE_ID='adapters'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
