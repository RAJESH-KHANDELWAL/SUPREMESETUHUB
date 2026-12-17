<?php
declare(strict_types=1);
/** Read-only package metadata manager for apache_cassandra; no network calls. */
function apache_cassandra_core_package_metadata(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/provider.json'), true, 512, JSON_THROW_ON_ERROR);
}
