<?php
/** Metadata-only facade for an Agriculture API family package. */
function get_package_metadata(): array {
 $package=basename(__DIR__); $provider=basename(dirname(__DIR__));
 return ['layer'=>'GLOBAL_API','provider_slug'=>substr($provider,0,-14),'api_family_id'=>substr($package,0,-14),'package'=>$package,'status'=>'DOCUMENTED_NOT_RUNTIME_VERIFIED','live_connection_verified'=>false,'requests_enabled'=>false];
}
