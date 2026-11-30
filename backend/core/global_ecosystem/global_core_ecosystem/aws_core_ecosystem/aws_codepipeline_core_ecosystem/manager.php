<?php
/** Metadata-only Core registry entry for CodePipeline. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"CodePipeline",'slug'=>"codepipeline",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
