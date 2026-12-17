<?php
/**
 * Entry point for the GLOBAL PHP ECOSYSTEM.
 * PHP runtime only: this does not boot Python/FastAPI or load secrets.
 */
declare(strict_types=1);

require_once __DIR__ . '/GlobalAlgorithmKernel.php';
require_once __DIR__ . '/google_php_ecosystem/bootstrap.php';
