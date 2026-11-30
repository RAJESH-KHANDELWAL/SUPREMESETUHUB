<?php
/** Metadata-only Core registry entry for AWS MCP Server. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"AWS MCP Server",'slug'=>"aws_mcp",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
