<?php
declare(strict_types=1);
/** Read-only CORE domain metadata facade. */
final class DomainManager {
 public const DOMAIN_ID='EMBEDDINGS_VECTORS_AND_RERANKING'; public const DOMAIN_NAME='Embeddings Vectors and Reranking'; public const LAYER='CORE';
 public static function status(): array { return ['success'=>true,'layer'=>self::LAYER,'domain_id'=>self::DOMAIN_ID,'metadata_only'=>true]; }
 public static function metadata(): array { return ['id'=>self::DOMAIN_ID,'name'=>self::DOMAIN_NAME,'description'=>"Embeddings, vector search and semantic ranking.",'layer'=>self::LAYER]; }
}
