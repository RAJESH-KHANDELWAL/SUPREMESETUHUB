<?php
declare(strict_types=1);

namespace GlobalEntityRelationships\CORE\Architecture\Layers;

final class Manager
{
    public static function status(): array
    {
        $root = dirname(__DIR__);
        $manifest = json_decode((string) file_get_contents($root . '/architecture_manifest.json'), true, 512, JSON_THROW_ON_ERROR);
        $layers = $manifest['layers'] ?? [];
        $present = true;
        foreach ($layers as $layer) {
            if (!is_file(__DIR__ . '/' . $layer['id'] . '/manager.py') || !is_file(__DIR__ . '/' . $layer['id'] . '/manager.php')) {
                $present = false;
                break;
            }
        }
        return ['success' => $present, 'ecosystem' => 'CORE', 'layer_count' => count($layers), 'all_layer_packages_present' => $present, 'implementation_status' => 'ARCHITECTURE_CONTRACT_ONLY'];
    }
}
