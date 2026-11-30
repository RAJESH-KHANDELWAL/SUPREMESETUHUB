<?php
declare(strict_types=1);
/** AWS Core shared testing capability metadata facade; no provider I/O. */
final class AwsSharedTestingManager { public static function status(): array { return ['success'=>true,'provider'=>'aws','package'=>'aws_shared_testing_core_ecosystem','capability'=>'testing','status'=>'SHARED_CORE_METADATA_ONLY','side_effects_enabled'=>false]; } }
