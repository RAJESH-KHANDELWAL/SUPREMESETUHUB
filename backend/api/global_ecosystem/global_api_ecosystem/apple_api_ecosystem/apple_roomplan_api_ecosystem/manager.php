<?php
/** Catalog manager for RoomPlan. */
final class AppleSDKFamilyManager {
 public const NAME = 'APPLE SDK API FAMILY';
 public const STATUS = 'DOCUMENTATION_CATALOG_ONLY';
 public const ECOSYSTEM_ID = 'roomplan';
 public const DISPLAY_NAME = 'RoomPlan';
 public const OFFICIAL_DOCS = 'https://developer.apple.com/documentation/roomplan';
 public function status(): array { return ['success'=>true,'ecosystem_id'=>self::ECOSYSTEM_ID,'name'=>self::DISPLAY_NAME,'status'=>self::STATUS,'official_docs'=>self::OFFICIAL_DOCS,'live_connection_verified'=>false,'api_calls_performed'=>0]; }
}
