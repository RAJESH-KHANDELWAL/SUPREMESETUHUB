<?php
/** Safe request classification for ADULT SEXUAL WELLNESS; scaffold only. */
const CATEGORY = 'ADULT SEXUAL WELLNESS';
const MINIMUM_AGE = 18;

function validate_request(?int $age, bool $consentConfirmed, string $purpose): array {
    if ($age === null || $age < MINIMUM_AGE) return ['allowed' => false, 'reason' => 'adult_only'];
    if (!$consentConfirmed) return ['allowed' => false, 'reason' => 'consent_required'];
    if (trim($purpose) === '') return ['allowed' => false, 'reason' => 'purpose_required'];
    return ['allowed' => true, 'category' => CATEGORY, 'review_required' => true];
}
