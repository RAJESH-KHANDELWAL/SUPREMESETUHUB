<?php
/** Backend Foundation PHP manager aligned with the repository Foundation contract. */
final class BackendFoundationManager {
    public const NAME = "BACKEND FOUNDATION";
    public const VERSION = "1.1.0";
    public function health(): array {
        $root = dirname(__DIR__, 2);
        $foundation = $root."/backend/foundation";
        $contractPath = $foundation."/architecture_contract.json";
        $contract = is_file($contractPath) ? json_decode((string) file_get_contents($contractPath), true) : null;
        $checks = [
            "foundation_package" => is_file($foundation."/__init__.py"),
            "foundation_manager_python" => is_file($foundation."/manager.py"),
            "foundation_manager_php" => is_file($foundation."/manager.php"),
            "architecture_contract" => is_file($contractPath),
            "architecture_contract_valid" => is_array($contract) && ($contract["layer"] ?? null) === "backend",
            "global_ecosystem" => is_dir($foundation."/global_ecosystem"),
            "global_ecosystem_manager_python" => is_file($foundation."/global_ecosystem/manager.py"),
            "global_ecosystem_manager_php" => is_file($foundation."/global_ecosystem/manager.php"),
            "root_foundation_manager_python" => is_file($root."/foundation/manager.py"),
            "root_foundation_manager_php" => is_file($root."/foundation/manager.php"),
            "frontend_foundation_manager_python" => is_file($root."/frontend/foundation/manager.py"),
            "frontend_foundation_manager_php" => is_file($root."/frontend/foundation/manager.php"),
        ];
        $connections = [
            "root_to_backend" => ["root_foundation_to_backend_foundation_connected","root_foundation_to_backend_foundation_connected.py","root_foundation_to_backend_foundation_connected.php"],
            "backend_to_root" => ["backend_foundation_to_root_foundation_connected","backend_foundation_to_root_foundation_connected.py","backend_foundation_to_root_foundation_connected.php"],
            "backend_to_frontend" => ["backend_foundation_to_frontend_foundation_connected","backend_foundation_to_frontend_foundation_connected.py","backend_foundation_to_frontend_foundation_connected.php"],
            "frontend_to_backend" => ["frontend_foundation_to_backend_foundation_connected","frontend_foundation_to_backend_foundation_connected.py","frontend_foundation_to_backend_foundation_connected.php"],
        ];
        foreach ($connections as $direction => [$folder, $pyFile, $phpFile]) {
            $base = $foundation."/".$folder;
            $checks[$direction."_folder"] = is_dir($base);
            $checks[$direction."_python"] = is_file($base."/".$pyFile);
            $checks[$direction."_php"] = is_file($base."/".$phpFile);
        }
        $healthy = !in_array(false, $checks, true);
        return ["name"=>self::NAME,"version"=>self::VERSION,"status"=>$healthy?"READY":"INCOMPLETE","checks"=>$checks,"healthy"=>$healthy,"contract"=>$contract ?: []];
    }
}
