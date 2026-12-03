<?php
/** Core policy rules for ADULT SEXUAL WELLNESS; scaffold only. */
const CATEGORY = 'ADULT SEXUAL WELLNESS';

function policy_decision(bool $allParticipantsAdults, bool $freelyGivenConsent,
                         bool $privacyRespected, bool $prohibitedRisk = false): array {
    $checks = [
        'adult_only' => $allParticipantsAdults,
        'consent' => $freelyGivenConsent,
        'privacy' => $privacyRespected,
        'no_prohibited_risk' => !$prohibitedRisk,
    ];
    return ['allowed' => !in_array(false, $checks, true), 'checks' => $checks,
            'requires_human_review' => true];
}
