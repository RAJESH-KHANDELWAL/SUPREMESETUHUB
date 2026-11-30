<?php
/** Metadata-only Core registry entry for VPC Lattice. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"VPC Lattice",'slug'=>"vpc_lattice_service",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
