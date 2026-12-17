<?php
/** Request-shape validation for the Mother and Father relationship ecosystem. */
const DOMAIN = 'mother_father';
const ALLOWED_RELATIONSHIP_TERMS = ["mother","father","parent","guardian"];

function validate_mother_father_relationship($payload): array {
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
