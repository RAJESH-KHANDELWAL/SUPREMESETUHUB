<?php
/** Mom–Daughter relationship core domain contract. */
return [
    'relationship_type' => 'mom_dau',
    'parent_role' => 'mother',
    'child_role' => 'daughter',
    'default_verification_state' => 'unverified',
    'consent_required' => true,
    'safeguarding_required' => true,
];
