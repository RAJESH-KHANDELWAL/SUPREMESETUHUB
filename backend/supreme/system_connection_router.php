<?php
declare(strict_types=1);

/** Resolve planned routes only; never authorize or initiate network traffic. */
function supreme_resolve_connection(string $source, string $target, string $mode = 'DIRECT'): array {
    $registry = json_decode(file_get_contents(__DIR__ . '/system_connection_registry.json'), true, 512, JSON_THROW_ON_ERROR);
    $mode = strtoupper($mode);
    foreach ($registry['edges'] as $edge) {
        if ($edge['source'] !== $source || $edge['target'] !== $target) continue;
        if (!in_array($mode, $edge['modes'], true)) throw new InvalidArgumentException('Unsupported connection mode');
        $direct = [$source, $target];
        $indirect = $edge['indirect_via'] ? [$source, $edge['indirect_via'], $target] : null;
        if ($mode === 'INDIRECT' && $indirect === null) throw new InvalidArgumentException('No indirect intermediary configured');
        $routes = $mode === 'DIRECT' ? [$direct] : ($mode === 'INDIRECT' ? [$indirect] : ($indirect ? [$direct, $indirect] : [$direct]));
        return ['routes' => $routes, 'mode' => $mode, 'status' => $edge['status'], 'authorized' => false, 'live' => false];
    }
    throw new InvalidArgumentException('Unknown connection pair');
}
