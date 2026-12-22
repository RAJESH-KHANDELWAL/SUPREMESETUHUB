"""Assessment and evidence types; not a credential authority."""
ASSESSMENT_TYPES = [
    {
        "id": "diagnostic",
        "name": "Diagnostic assessment"
    },
    {
        "id": "formative",
        "name": "Formative assessment"
    },
    {
        "id": "summative",
        "name": "Summative assessment"
    },
    {
        "id": "standardized_exam",
        "name": "Standardized examination"
    },
    {
        "id": "performance",
        "name": "Performance and practical assessment"
    },
    {
        "id": "portfolio",
        "name": "Portfolio and evidence assessment"
    },
    {
        "id": "project",
        "name": "Project and inquiry assessment"
    },
    {
        "id": "oral_viva",
        "name": "Oral examination and viva"
    },
    {
        "id": "peer_self",
        "name": "Peer and self assessment"
    },
    {
        "id": "workplace_observation",
        "name": "Workplace observation"
    },
    {
        "id": "competency",
        "name": "Competency-based assessment"
    },
    {
        "id": "recognition_prior_learning",
        "name": "Recognition of prior learning"
    }
]
def list_assessment_types(): return [dict(x) for x in ASSESSMENT_TYPES]
