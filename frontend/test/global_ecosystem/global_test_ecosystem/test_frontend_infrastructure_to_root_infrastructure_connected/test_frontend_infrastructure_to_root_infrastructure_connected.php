<?php
/** Directional infrastructure test connection: frontend -> root. */
final class FrontendToRootInfrastructureTestConnection
{
    public const SOURCE_ECOSYSTEM = 'frontend';
    public const TARGET_ECOSYSTEM = 'root';
    public const CONNECTION_TYPE = 'infrastructure';
    public const EXPECTED_FOLDER = 'test_frontend_infrastructure_to_root_infrastructure_connected';
    public static function validateConnectionMetadata(): bool
    {
        return in_array(self::SOURCE_ECOSYSTEM, ['backend', 'frontend', 'root'], true)
            && in_array(self::TARGET_ECOSYSTEM, ['backend', 'frontend', 'root'], true)
            && self::SOURCE_ECOSYSTEM !== self::TARGET_ECOSYSTEM
            && in_array(self::CONNECTION_TYPE, ['foundation', 'infrastructure'], true)
            && self::EXPECTED_FOLDER === 'test_' . self::SOURCE_ECOSYSTEM . '_' . self::CONNECTION_TYPE . '_to_' . self::TARGET_ECOSYSTEM . '_' . self::CONNECTION_TYPE . '_connected';
    }
}
