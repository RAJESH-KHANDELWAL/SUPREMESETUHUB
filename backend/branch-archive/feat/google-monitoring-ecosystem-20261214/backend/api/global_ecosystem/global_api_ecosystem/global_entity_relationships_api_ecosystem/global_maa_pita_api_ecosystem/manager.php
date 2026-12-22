<?php
/** Request-shape validation for the Maa and Pita relationship ecosystem. */
const DOMAIN = 'maa_pita';
const ALLOWED_RELATIONSHIP_TERMS = ["maa","pita","mother","father","parent"];

function validate_maa_pita_relationship($payload): array {
    if (!is_array($payload)) {
        return ['valid' => false, 'errors' => ['payload_must_be_array']];
    }
    $subject = $payload['subject_role'] ?? null;
    $related = $payload['related_role'] ?? null;
    if (!is_string($subject) || !is_string($related)) {
        return ['valid' => false, 'errors' => ['subject_role_and_related_role_required']];
    }
    $allowed = ALLOWED_RELATIONSHIP_TERMS;
    if (!in_array(strtolower(trim($subject)), $allowed, true) || !in_array(strtolower(trim($related)), $allowed, true)) {
        return ['valid' => false, 'errors' => ['role_outside_domain_vocabulary']];
    }
    return ['valid' => true, 'domain' => DOMAIN, 'relationship' => [strtolower(trim($subject)), strtolower(trim($related))]];
}
