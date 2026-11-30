<?php
/** Metadata-only Core registry entry for Network Firewall. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Network Firewall",'slug'=>"network_firewall",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
