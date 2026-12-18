<?php
declare(strict_types=1);
/** AWS Core shared security capability metadata facade; no provider I/O. */
final class AwsSharedSecurityManager { public static function status(): array { return ['success'=>true,'provider'=>'aws','package'=>'aws_shared_security_core_ecosystem','capability'=>'security','status'=>'SHARED_CORE_METADATA_ONLY','side_effects_enabled'=>false]; } }
