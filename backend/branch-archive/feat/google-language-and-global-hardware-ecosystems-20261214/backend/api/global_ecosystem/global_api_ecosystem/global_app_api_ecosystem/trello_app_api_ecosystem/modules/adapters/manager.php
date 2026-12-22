<?php
/** adapters metadata manager for Trello APP API. */
final class TrelloAdaptersApiModule { public const PROVIDER_ID='trello'; public const MODULE_ID='adapters'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
