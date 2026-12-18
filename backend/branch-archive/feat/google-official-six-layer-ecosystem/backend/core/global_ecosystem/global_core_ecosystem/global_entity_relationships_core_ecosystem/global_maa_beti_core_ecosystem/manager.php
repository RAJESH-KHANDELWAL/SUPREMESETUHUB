<?php
/** Maa–Beti relationship core domain contract. */
return [
    'relationship_type' => 'maa_beti',
    'parent_role' => 'maa',
    'child_role' => 'beti',
    'default_verification_state' => 'unverified',
    'consent_required' => true,
    'safeguarding_required' => true,
];
