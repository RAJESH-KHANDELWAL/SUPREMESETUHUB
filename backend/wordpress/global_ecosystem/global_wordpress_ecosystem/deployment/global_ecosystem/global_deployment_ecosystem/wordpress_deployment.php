<?php
/**
 * Read-only WordPress mirror entry validation. No activation or remote writes.
 */
declare(strict_types=1);

function supreme_wordpress_deployment_validate(string $mirrorRoot): array
{
    $config = json_decode(file_get_contents(__DIR__ . '/wordpress_deployment.json'), true, 512, JSON_THROW_ON_ERROR);
    $root = realpath($mirrorRoot);
    if ($root === false || !is_dir($root)) {
        throw new RuntimeException('Mirror root does not exist');
    }
    $results = [];
    foreach ($config['plugins'] as $plugin) {
        $entry = realpath($root . '/' . $config['source_root'] . '/' . $plugin['source'] . '/' . $plugin['entry']);
        $valid = $entry !== false && str_starts_with($entry, $root . DIRECTORY_SEPARATOR) && is_file($entry) && is_readable($entry);
        $results[$plugin['wordpress_gate']] = $valid;
    }
    return ['entries' => $results, 'ready' => !in_array(false, $results, true), 'remote_deployment' => false];
}
