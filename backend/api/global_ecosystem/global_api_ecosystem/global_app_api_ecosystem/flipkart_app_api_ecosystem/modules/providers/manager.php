<?php
/** providers metadata manager for Flipkart APP API. */
final class FlipkartProvidersApiModule { public const PROVIDER_ID='flipkart'; public const MODULE_ID='providers'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
