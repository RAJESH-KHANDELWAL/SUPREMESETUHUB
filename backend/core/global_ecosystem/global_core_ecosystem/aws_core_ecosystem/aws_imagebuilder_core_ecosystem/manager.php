<?php
/** Metadata-only Core registry entry for EC2 Image Builder. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"EC2 Image Builder",'slug'=>"imagebuilder",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
