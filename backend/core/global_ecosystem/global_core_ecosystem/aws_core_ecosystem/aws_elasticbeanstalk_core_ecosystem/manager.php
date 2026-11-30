<?php
/** Metadata-only Core registry entry for Elastic Beanstalk. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Elastic Beanstalk",'slug'=>"elasticbeanstalk",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
