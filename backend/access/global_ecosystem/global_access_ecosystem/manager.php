<?php
/** Read-only policy facade. Enforcement remains centralized in the Python access service. */
final class GlobalAccessEcosystemManager {
    private string $policy;
    private string $assignments;
    public function __construct(?string $policy = null, ?string $assignments = null) {
        $this->policy = $policy ?? __DIR__ . '/access_policy.json';
        $this->assignments = $assignments ?? __DIR__ . '/role_assignments.json';
    }
    public function getPolicy(): array {
        return json_decode(file_get_contents($this->policy), true, 512, JSON_THROW_ON_ERROR);
    }
    public function getAssignments(): array {
        return json_decode(file_get_contents($this->assignments), true, 512, JSON_THROW_ON_ERROR);
    }
}
