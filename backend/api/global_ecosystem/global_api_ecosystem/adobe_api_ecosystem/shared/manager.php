<?php
declare(strict_types=1);

/** Shared Adobe API transport package metadata. */
return new class {
    public function getMetadata(): array
    {
        return [
            'vendor' => 'Adobe',
            'package_id' => 'ADOBE-SHARED-API',
            'transport' => 'HTTPS_JSON',
            'automatic_post_retries' => false,
            'secret_logging' => false,
            'live_connection_verified' => false,
        ];
    }
};
