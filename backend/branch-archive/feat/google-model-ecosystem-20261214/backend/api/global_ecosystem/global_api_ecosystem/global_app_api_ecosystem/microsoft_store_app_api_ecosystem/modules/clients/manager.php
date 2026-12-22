<?php
/** clients metadata manager for Microsoft Store APP API. */
final class MicrosoftStoreClientsApiModule { public const PROVIDER_ID='microsoft_store'; public const MODULE_ID='clients'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
