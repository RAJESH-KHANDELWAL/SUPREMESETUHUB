<?php
/** Core policy rules for KAMASUTRA & INTIMACY; scaffold only. */
const CATEGORY = 'KAMASUTRA & INTIMACY';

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
