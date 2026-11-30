<?php
/** Metadata-only Core registry entry for Red Hat OpenShift Service on AWS. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Red Hat OpenShift Service on AWS",'slug'=>"rosa",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
