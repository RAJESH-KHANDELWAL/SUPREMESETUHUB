<?php
declare(strict_types=1);
/** Read-only CORE domain metadata facade. */
final class DomainManager {
 public const DOMAIN_ID='SEARCH_RAG_AND_KNOWLEDGE_RETRIEVAL'; public const DOMAIN_NAME='Search RAG and Knowledge Retrieval'; public const LAYER='CORE';
 public static function status(): array { return ['success'=>true,'layer'=>self::LAYER,'domain_id'=>self::DOMAIN_ID,'metadata_only'=>true]; }
 public static function metadata(): array { return ['id'=>self::DOMAIN_ID,'name'=>self::DOMAIN_NAME,'description'=>"Search, retrieval and knowledge discovery.",'layer'=>self::LAYER]; }
}
