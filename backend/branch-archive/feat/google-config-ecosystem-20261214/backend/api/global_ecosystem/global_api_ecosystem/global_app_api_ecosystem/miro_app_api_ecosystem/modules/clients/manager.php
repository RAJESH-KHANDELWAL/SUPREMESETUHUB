<?php
/** clients metadata manager for Miro APP API. */
final class MiroClientsApiModule { public const PROVIDER_ID='miro'; public const MODULE_ID='clients'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
