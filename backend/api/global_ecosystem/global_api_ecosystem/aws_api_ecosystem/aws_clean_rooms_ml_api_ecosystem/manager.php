<?php
/** Metadata-only API registry entry for AWS Clean Rooms ML; no live API adapter is implied. */
final class AwsApiServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"AWS Clean Rooms ML",'slug'=>"clean_rooms_ml",'official_api_verified'=>false,'api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false,'status'=>'OFFICIAL_API_REFERENCE_NOT_YET_RECONCILED']; }
}
