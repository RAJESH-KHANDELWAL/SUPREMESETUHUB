<?php
/** Father–Son relationship core domain contract. */
return [
    'relationship_type' => 'father_son',
    'parent_role' => 'father',
    'child_role' => 'son',
    'default_verification_state' => 'unverified',
    'consent_required' => true,
    'safeguarding_required' => true,
];
