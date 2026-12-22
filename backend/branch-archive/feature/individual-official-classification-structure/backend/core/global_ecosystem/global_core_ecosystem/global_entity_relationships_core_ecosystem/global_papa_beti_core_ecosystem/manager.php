<?php
/** Papa–Beti relationship core domain contract. */
return [
    'relationship_type' => 'papa_beti',
    'parent_role' => 'papa',
    'child_role' => 'beti',
    'default_verification_state' => 'unverified',
    'consent_required' => true,
    'safeguarding_required' => true,
];
