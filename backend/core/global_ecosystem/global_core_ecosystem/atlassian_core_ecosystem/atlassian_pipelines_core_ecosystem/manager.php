<?php
declare(strict_types=1);
/** Bitbucket Pipelines Core metadata facade; no API transport or live connection. */
final class AtlassianPipelinesCoreManager {
 public static function product(): array { return ['provider'=>'atlassian','product_id'=>'pipelines','product_name'=>'Bitbucket Pipelines','layer'=>'CORE','core_path'=>'backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_pipelines_core_ecosystem','live_connection_verified'=>false]; }
}
