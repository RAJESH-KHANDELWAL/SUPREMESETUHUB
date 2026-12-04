<?php
/** Canonical role vocabulary for the Mother and Father relationship ecosystem. */
const DOMAIN = 'mother_father';
const ROLE_VOCABULARY = ["mother","father","parent","guardian"];

function normalize_mother_father_role($value): string {
    if (!is_string($value)) {
        throw new InvalidArgumentException('role must be a string');
    }
    $normalized = strtolower(trim($value));
    if (!in_array($normalized, ROLE_VOCABULARY, true)) {
        throw new InvalidArgumentException('role is outside this ecosystem vocabulary');
    }
    return $normalized;
}

function describe_mother_father_relationship($subjectRole, $relatedRole): array {
    return ['domain' => DOMAIN, 'subject_role' => normalize_mother_father_role($subjectRole), 'related_role' => normalize_mother_father_role($relatedRole)];
}
