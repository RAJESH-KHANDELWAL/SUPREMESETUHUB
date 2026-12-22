<?php
/** Canonical role vocabulary for the Maa and Pita relationship ecosystem. */
const DOMAIN = 'maa_pita';
const ROLE_VOCABULARY = ["maa","pita","mother","father","parent"];

function normalize_maa_pita_role($value): string {
    if (!is_string($value)) {
        throw new InvalidArgumentException('role must be a string');
    }
    $normalized = strtolower(trim($value));
    if (!in_array($normalized, ROLE_VOCABULARY, true)) {
        throw new InvalidArgumentException('role is outside this ecosystem vocabulary');
    }
    return $normalized;
}

function describe_maa_pita_relationship($subjectRole, $relatedRole): array {
    return ['domain' => DOMAIN, 'subject_role' => normalize_maa_pita_role($subjectRole), 'related_role' => normalize_maa_pita_role($relatedRole)];
}
