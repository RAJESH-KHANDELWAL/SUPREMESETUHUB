<?php
/** Metadata-only Core registry entry for Kinesis Video Streams. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Kinesis Video Streams",'slug'=>"akv",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
