<?php
/** Canonical role vocabulary for the Male baby relationship ecosystem. */
const DOMAIN = 'male_baby';
const ROLE_VOCABULARY = ["male","baby","child","infant"];

function normalize_male_baby_role($value): string {
    if (!is_string($value)) {
        throw new InvalidArgumentException('role must be a string');
    }
    $normalized = strtolower(trim($value));
    if (!in_array($normalized, ROLE_VOCABULARY, true)) {
        throw new InvalidArgumentException('role is outside this ecosystem vocabulary');
    }
    return $normalized;
}

function describe_male_baby_relationship($subjectRole, $relatedRole): array {
    return ['domain' => DOMAIN, 'subject_role' => normalize_male_baby_role($subjectRole), 'related_role' => normalize_male_baby_role($relatedRole)];
}
