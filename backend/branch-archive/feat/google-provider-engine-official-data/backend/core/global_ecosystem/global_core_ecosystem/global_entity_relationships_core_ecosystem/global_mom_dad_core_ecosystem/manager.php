<?php
/** Canonical role vocabulary for the Mom and Dad relationship ecosystem. */
const DOMAIN = 'mom_dad';
const ROLE_VOCABULARY = ["mother","father","mom","dad","parent"];

function normalize_mom_dad_role($value): string {
    if (!is_string($value)) {
        throw new InvalidArgumentException('role must be a string');
    }
    $normalized = strtolower(trim($value));
    if (!in_array($normalized, ROLE_VOCABULARY, true)) {
        throw new InvalidArgumentException('role is outside this ecosystem vocabulary');
    }
    return $normalized;
}

function describe_mom_dad_relationship($subjectRole, $relatedRole): array {
    return ['domain' => DOMAIN, 'subject_role' => normalize_mom_dad_role($subjectRole), 'related_role' => normalize_mom_dad_role($relatedRole)];
}
