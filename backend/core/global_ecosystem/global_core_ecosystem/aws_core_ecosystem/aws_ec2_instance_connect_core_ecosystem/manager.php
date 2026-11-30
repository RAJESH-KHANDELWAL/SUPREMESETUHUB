<?php
/** Metadata-only Core registry entry for EC2 Instance Connect. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"EC2 Instance Connect",'slug'=>"ec2_instance_connect",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
