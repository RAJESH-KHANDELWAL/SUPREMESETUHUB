<?php
declare(strict_types=1);
/** Cohere model-list endpoint metadata only. */
final class CohereModelsApiManager { public static function getCatalog(): array { return ['name'=>'Models','method'=>'GET','path'=>'/v1/models','version'=>'v1','url'=>'https://docs.cohere.com/reference/list-models','live_call_enabled'=>false]; } }
