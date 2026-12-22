<?php
/** Mom–Son relationship core domain contract. */
return [
    'relationship_type' => 'mom_son',
    'parent_role' => 'mother',
    'child_role' => 'son',
    'default_verification_state' => 'unverified',
    'consent_required' => true,
    'safeguarding_required' => true,
];
