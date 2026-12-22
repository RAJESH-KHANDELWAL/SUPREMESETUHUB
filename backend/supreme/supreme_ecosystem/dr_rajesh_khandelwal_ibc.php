<?php
/** SUPREME ECOSYSTEM view of the canonical DR RAJESH KHANDELWAL IBC identity. */
declare(strict_types=1);

$canonicalIdentity = require __DIR__ . '/../dr_rajesh_khandelwal_ibc/dr_rajesh_khandelwal_ibc.php';
$brandIdentity = require __DIR__ . '/brand_identity.php';

return array_merge(
    $canonicalIdentity,
    $brandIdentity,
    ['scope' => 'SUPREME_ECOSYSTEM']
);
