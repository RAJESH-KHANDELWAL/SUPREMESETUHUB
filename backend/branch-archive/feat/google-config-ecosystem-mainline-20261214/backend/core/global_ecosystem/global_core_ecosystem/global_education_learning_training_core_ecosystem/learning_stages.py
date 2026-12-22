"""Learning lifecycle stages; age and grade boundaries are jurisdiction-dependent."""
LEARNING_STAGES = [
    {
        "id": "early_childhood",
        "name": "Early Childhood",
        "description": "Birth to approximately age 8; developmental, play-based and foundational learning"
    },
    {
        "id": "primary",
        "name": "Primary",
        "description": "Foundational literacy, numeracy, inquiry and broad curriculum"
    },
    {
        "id": "middle",
        "name": "Middle Years",
        "description": "Subject introduction, conceptual development and interdisciplinary learning"
    },
    {
        "id": "secondary",
        "name": "Secondary",
        "description": "Advanced subject learning, applied projects and pathway exploration"
    },
    {
        "id": "senior_secondary",
        "name": "Senior Secondary",
        "description": "Specialization, board or school-leaving qualifications and transition preparation"
    },
    {
        "id": "post_secondary",
        "name": "Post-secondary",
        "description": "Certificate, diploma, undergraduate and professional entry pathways"
    },
    {
        "id": "undergraduate",
        "name": "Undergraduate",
        "description": "Bachelor-level disciplinary and interdisciplinary learning"
    },
    {
        "id": "postgraduate",
        "name": "Postgraduate",
        "description": "Advanced taught study, professional specialization and research preparation"
    },
    {
        "id": "doctoral",
        "name": "Doctoral and Postdoctoral",
        "description": "Original research, scholarly contribution and advanced research development"
    },
    {
        "id": "adult_lifelong",
        "name": "Adult and Lifelong",
        "description": "Adult foundational learning, continuing education, reskilling and personal enrichment"
    }
]
def list_learning_stages(): return [dict(x) for x in LEARNING_STAGES]
