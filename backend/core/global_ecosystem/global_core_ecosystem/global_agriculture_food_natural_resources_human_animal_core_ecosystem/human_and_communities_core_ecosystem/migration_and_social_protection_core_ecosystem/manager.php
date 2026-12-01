<?php
/** Metadata-only facade for an Agriculture CORE subdomain package. */
function get_package_metadata(): array {
 $package=basename(__DIR__); $domain=basename(dirname(__DIR__));
 return ['layer'=>'GLOBAL_CORE','domain_id'=>substr($domain,0,-15),'subdomain_id'=>substr($package,0,-15),'package'=>$package,'status'=>'REGISTERED_METADATA','runtime_verified'=>false];
}
