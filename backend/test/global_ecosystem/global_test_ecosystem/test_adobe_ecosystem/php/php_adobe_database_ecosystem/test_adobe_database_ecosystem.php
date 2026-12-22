<?php
declare(strict_types=1);
$root = dirname(__DIR__, 7) . '/backend/database/global_ecosystem/global_database_ecosystem/adobe_database_ecosystem';
$expected = ['adobe_acrobat_sign_database_ecosystem','adobe_commerce_database_ecosystem','adobe_creative_cloud_assets_database_ecosystem','adobe_experience_platform_database_ecosystem','adobe_firefly_services_database_ecosystem','adobe_oauth_identity_database_ecosystem','adobe_pdf_services_database_ecosystem','adobe_video_frameio_database_ecosystem'];
$names = array_map('basename', glob($root . '/*', GLOB_ONLYDIR) ?: []);
sort($names); sort($expected);
if ($names !== $expected) { throw new RuntimeException('Adobe database scaffold inventory mismatch.'); }
foreach ($expected as $name) if (!is_file($root . '/' . $name . '/.gitkeep')) throw new RuntimeException('Missing scaffold marker: ' . $name);
if (is_file($root . '/manager.php')) throw new RuntimeException('Database scaffold must not claim a runtime manager.');
echo "ADOBE DATABASE PHP TESTS: PASS\n";
