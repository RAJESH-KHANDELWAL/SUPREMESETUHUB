<?php
declare(strict_types=1);

/** Adobe OAuth identity package metadata; no token exchange is performed. */
return new class {
    public function getMetadata(): array
    {
        return [
            'vendor' => 'Adobe',
            'package_id' => 'ADOBE-OAUTH-IDENTITY-API',
            'source_url' => 'https://developer.adobe.com/developer-console/docs/guides/',
            'implementation_status' => 'CATALOG_ONLY',
            'live_connection_verified' => false,
        ];
    }
};
