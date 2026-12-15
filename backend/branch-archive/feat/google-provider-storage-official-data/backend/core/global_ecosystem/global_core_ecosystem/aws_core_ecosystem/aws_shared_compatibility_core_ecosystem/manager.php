<?php
declare(strict_types=1);
/** AWS Core shared compatibility capability metadata facade; no provider I/O. */
final class AwsSharedCompatibilityManager { public static function status(): array { return ['success'=>true,'provider'=>'aws','package'=>'aws_shared_compatibility_core_ecosystem','capability'=>'compatibility','status'=>'SHARED_CORE_METADATA_ONLY','side_effects_enabled'=>false]; } }
