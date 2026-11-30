<?php
/** Metadata-only Core registry entry for Kinesis Data Streams. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Kinesis Data Streams",'slug'=>"ak",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
