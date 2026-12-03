<?php
declare(strict_types=1);
/** Read-only CORE domain metadata facade. */
final class DomainManager {
 public const DOMAIN_ID='COMPUTER_VISION_AND_DOCUMENT_AI'; public const DOMAIN_NAME='Computer Vision and Document AI'; public const LAYER='CORE';
 public static function status(): array { return ['success'=>true,'layer'=>self::LAYER,'domain_id'=>self::DOMAIN_ID,'metadata_only'=>true]; }
 public static function metadata(): array { return ['id'=>self::DOMAIN_ID,'name'=>self::DOMAIN_NAME,'description'=>"Vision, OCR, document intelligence and extraction.",'layer'=>self::LAYER]; }
}
