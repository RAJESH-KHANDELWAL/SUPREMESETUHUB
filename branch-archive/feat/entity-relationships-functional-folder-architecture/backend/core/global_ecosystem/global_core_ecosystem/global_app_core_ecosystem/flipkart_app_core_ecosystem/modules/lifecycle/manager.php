<?php
/** lifecycle metadata manager for Flipkart APP CORE. */
final class FlipkartLifecycleCoreModule { public const PROVIDER_ID='flipkart'; public const MODULE_ID='lifecycle'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
