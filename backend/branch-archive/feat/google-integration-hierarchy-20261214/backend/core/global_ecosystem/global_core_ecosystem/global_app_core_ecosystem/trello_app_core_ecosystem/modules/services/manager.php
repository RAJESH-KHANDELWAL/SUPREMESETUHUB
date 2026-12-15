<?php
/** services metadata manager for Trello APP CORE. */
final class TrelloServicesCoreModule { public const PROVIDER_ID='trello'; public const MODULE_ID='services'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
