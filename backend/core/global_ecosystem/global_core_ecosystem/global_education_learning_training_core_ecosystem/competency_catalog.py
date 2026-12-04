"""Cross-domain competency framework descriptors."""
COMPETENCIES = [
    {
        "id": "literacy_numeracy",
        "name": "Literacy and numeracy"
    },
    {
        "id": "communication",
        "name": "Communication and multilingual capability"
    },
    {
        "id": "collaboration",
        "name": "Collaboration and teamwork"
    },
    {
        "id": "critical_thinking",
        "name": "Critical thinking and problem solving"
    },
    {
        "id": "creativity",
        "name": "Creativity and innovation"
    },
    {
        "id": "digital",
        "name": "Digital and information literacy"
    },
    {
        "id": "data_ai",
        "name": "Data and AI literacy"
    },
    {
        "id": "civic",
        "name": "Civic and intercultural competence"
    },
    {
        "id": "personal_social",
        "name": "Personal and social capability"
    },
    {
        "id": "learning_to_learn",
        "name": "Learning to learn and metacognition"
    },
    {
        "id": "entrepreneurial",
        "name": "Entrepreneurial capability"
    },
    {
        "id": "sustainability",
        "name": "Sustainability competence"
    },
    {
        "id": "professional",
        "name": "Occupational and professional competence"
    },
    {
        "id": "ethical",
        "name": "Ethical reasoning and responsible practice"
    }
]
def list_competencies(): return [dict(x) for x in COMPETENCIES]
