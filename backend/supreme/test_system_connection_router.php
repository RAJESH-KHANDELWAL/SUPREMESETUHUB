<?php
declare(strict_types=1);
require_once __DIR__ . '/system_connection_router.php';
function check_route(bool $ok): void { if (!$ok) throw new RuntimeException('Route assertion failed'); }
$registry = json_decode(file_get_contents(__DIR__ . '/system_connection_registry.json'), true, 512, JSON_THROW_ON_ERROR);
$pairs = [];
foreach ($registry['edges'] as $e) $pairs[$e['source'] . ':' . $e['target']] = true;
check_route(count($pairs) === 42);
foreach ($registry['edges'] as $e) {
    $a = $e['source']; $b = $e['target'];
    check_route(isset($pairs[$b . ':' . $a]));
    $r = supreme_resolve_connection($a, $b);
    check_route($r['routes'] === [[$a, $b]] && !$r['authorized'] && !$r['live']);
    $h = supreme_resolve_connection($a, $b, 'HYBRID');
    check_route(count($h['routes']) === ($e['indirect_via'] ? 2 : 1));
    if ($e['indirect_via']) {
        check_route(supreme_resolve_connection($a, $b, 'INDIRECT')['routes'] === [[$a, $e['indirect_via'], $b]]);
    } else {
        try { supreme_resolve_connection($a, $b, 'INDIRECT'); throw new RuntimeException('Expected rejection'); }
        catch (InvalidArgumentException $expected) {}
    }
}
try { supreme_resolve_connection('UNKNOWN', 'UNKNOWN'); throw new RuntimeException('Expected rejection'); }
catch (InvalidArgumentException $expected) {}
echo "Connection route checks passed\n";
