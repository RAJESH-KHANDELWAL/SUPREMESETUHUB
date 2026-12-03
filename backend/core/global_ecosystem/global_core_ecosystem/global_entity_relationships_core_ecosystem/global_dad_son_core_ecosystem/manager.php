<?php
/** Dad–Son relationship core domain contract. */
return [
    'relationship_type' => 'dad_son',
    'parent_role' => 'father',
    'child_role' => 'son',
    'default_verification_state' => 'unverified',
    'consent_required' => true,
    'safeguarding_required' => true,
];
