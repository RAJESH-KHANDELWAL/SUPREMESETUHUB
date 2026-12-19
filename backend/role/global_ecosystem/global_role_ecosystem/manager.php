<?php
/** Unicode-friendly role catalog facade. Authorization is enforced by the Python RBAC service. */
final class GlobalRoleEcosystemManager {
    private string $registry;
    public function __construct(?string $registry = null) {
        $this->registry = $registry ?? __DIR__ . '/roles.json';
    }
    public function listRoles(): array {
        $data = json_decode(file_get_contents($this->registry), true, 512, JSON_THROW_ON_ERROR);
        return array_merge($data['system_roles'] ?? [], $data['custom_roles'] ?? []);
    }
    public function validateDisplayName(string $name): bool {
        $length = preg_match_all('/./us', trim($name));
        return $length >= 1 && $length <= 100;
    }
}
