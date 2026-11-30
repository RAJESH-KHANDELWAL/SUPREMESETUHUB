<?php
/** Metadata-only Core registry entry for AWS Serverless Application Repository. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"AWS Serverless Application Repository",'slug'=>"serverlessrepo",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
