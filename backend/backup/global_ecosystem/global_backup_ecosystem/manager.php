<?php
/** Global Backup Ecosystem PHP entry point. */

return [
    "ecosystem" => "global_backup_ecosystem",
    "implementation" => "python_backend_backup_service",
    "execution_enabled" => false,
    "note" => "Physical backup execution requires a verified provider adapter.",
];
