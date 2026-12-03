<?php
/** Canonical role vocabulary for the Female baby relationship ecosystem. */
const DOMAIN = 'female_baby';
const ROLE_VOCABULARY = ["female","baby","child","infant"];

function normalize_female_baby_role($value): string {
    if (!is_string($value)) {
        throw new InvalidArgumentException('role must be a string');
    }
    $normalized = strtolower(trim($value));
    if (!in_array($normalized, ROLE_VOCABULARY, true)) {
        throw new InvalidArgumentException('role is outside this ecosystem vocabulary');
    }
    return $normalized;
}

function describe_female_baby_relationship($subjectRole, $relatedRole): array {
    return ['domain' => DOMAIN, 'subject_role' => normalize_female_baby_role($subjectRole), 'related_role' => normalize_female_baby_role($relatedRole)];
}
