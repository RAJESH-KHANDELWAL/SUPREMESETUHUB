<?php
/** AWS API manager backed by the official General Reference snapshot. */
final class AwsServiceApiManager {
    private array $entry;
    private static function slug(string $value): string {
        $value = strtolower(trim($value));
        $value = preg_replace('/[^a-z0-9]+/', '_', $value);
        return trim((string)$value, '_');
    }
    public function __construct(?string $directory = null) {
        $dir = $directory ?? __DIR__;
        $package = basename($dir);
        $id = preg_replace('/^aws_|_api_ecosystem$/', '', $package);
        $root = dirname($dir, 6);
        $file = $root . '/backend/api/global_ecosystem/global_api_ecosystem/aws_api_ecosystem/aws_official_service_inventory.json';
        $data = json_decode((string)file_get_contents($file), true);
        if (!is_array($data['entries'] ?? null)) { throw new RuntimeException('AWS General Reference inventory unavailable'); }
        foreach ($data['entries'] as $entry) {
            if (self::slug((string)$entry['official_name']) === $id) { $this->entry = $entry; return; }
        }
        throw new RuntimeException('AWS General Reference entry not found: ' . $id);
    }
    public function metadata(): array { return $this->entry; }
    public function status(): array { return ['success'=>true,'provider'=>'aws','ecosystem_type'=>'api','catalog_only'=>true,'connected'=>false,'live_connection_verified'=>false,'metadata'=>$this->entry]; }
    public function health(): array { return ['healthy'=>true,'mode'=>'metadata_only','network_requests_enabled'=>false]; }
}
function get_manager(): AwsServiceApiManager { return new AwsServiceApiManager(); }
