"""A-Z education and learning discovery index."""
ALPHABETICAL_INDEX = [
    {
        "letter": "A",
        "terms": [
            "Accreditation",
            "adult learning",
            "assessment",
            "accessibility",
            "apprenticeship",
            "academic integrity"
        ]
    },
    {
        "letter": "B",
        "terms": [
            "Basic education",
            "blended learning",
            "board examinations",
            "budgeting literacy",
            "biodiversity"
        ]
    },
    {
        "letter": "C",
        "terms": [
            "Curriculum",
            "credentials",
            "competency",
            "childcare",
            "computing",
            "civic education"
        ]
    },
    {
        "letter": "D",
        "terms": [
            "Distance learning",
            "diploma",
            "digital literacy",
            "disability inclusion",
            "data literacy"
        ]
    },
    {
        "letter": "E",
        "terms": [
            "Early childhood",
            "examinations",
            "education policy",
            "employability",
            "ethics"
        ]
    },
    {
        "letter": "F",
        "terms": [
            "Foundational learning",
            "finance literacy",
            "formative assessment",
            "faculty development"
        ]
    },
    {
        "letter": "G",
        "terms": [
            "Global citizenship",
            "governance",
            "guidance",
            "geography",
            "graduate education"
        ]
    },
    {
        "letter": "H",
        "terms": [
            "Higher education",
            "health literacy",
            "home schooling",
            "hospitality",
            "human rights"
        ]
    },
    {
        "letter": "I",
        "terms": [
            "Inclusive education",
            "instruction design",
            "information literacy",
            "internships",
            "innovation"
        ]
    },
    {
        "letter": "J",
        "terms": [
            "Job readiness",
            "journalism",
            "judicial education",
            "language learning"
        ]
    },
    {
        "letter": "K",
        "terms": [
            "Knowledge services",
            "kindergarten",
            "key competencies",
            "knowledge management"
        ]
    },
    {
        "letter": "L",
        "terms": [
            "Lifelong learning",
            "literacy",
            "language",
            "libraries",
            "learning analytics"
        ]
    },
    {
        "letter": "M",
        "terms": [
            "Medical education",
            "mathematics",
            "microcredentials",
            "mentoring",
            "media literacy"
        ]
    },
    {
        "letter": "N",
        "terms": [
            "Numeracy",
            "non-formal education",
            "nutrition",
            "nursing",
            "networked learning"
        ]
    },
    {
        "letter": "O",
        "terms": [
            "Open schooling",
            "online learning",
            "occupational skills",
            "outcomes",
            "open educational resources"
        ]
    },
    {
        "letter": "P",
        "terms": [
            "Pedagogy",
            "qualifications",
            "portfolios",
            "professional development",
            "public policy"
        ]
    },
    {
        "letter": "Q",
        "terms": [
            "Quality assurance",
            "qualifications",
            "quantitative research",
            "quality improvement"
        ]
    },
    {
        "letter": "R",
        "terms": [
            "Research",
            "recognition of prior learning",
            "reading",
            "reskilling",
            "regional frameworks"
        ]
    },
    {
        "letter": "S",
        "terms": [
            "School education",
            "skills",
            "science",
            "special needs",
            "sustainability",
            "student support"
        ]
    },
    {
        "letter": "T",
        "terms": [
            "Technical education",
            "teacher development",
            "training",
            "tourism",
            "testing"
        ]
    },
    {
        "letter": "U",
        "terms": [
            "Undergraduate education",
            "universal design for learning",
            "upskilling",
            "university governance"
        ]
    },
    {
        "letter": "V",
        "terms": [
            "Vocational education",
            "virtual classrooms",
            "values education",
            "verification"
        ]
    },
    {
        "letter": "W",
        "terms": [
            "Work-based learning",
            "wellbeing",
            "workplace assessment",
            "writing",
            "world languages"
        ]
    },
    {
        "letter": "X",
        "terms": [
            "Experiential learning",
            "cross-disciplinary projects",
            "cross-border education"
        ]
    },
    {
        "letter": "Y",
        "terms": [
            "Youth development",
            "yoga and wellbeing education",
            "year-level progression"
        ]
    },
    {
        "letter": "Z",
        "terms": [
            "Zero-barrier access",
            "zone-based education planning",
            "lifelong learning pathways"
        ]
    }
]
def list_alphabetical_index(): return [{"letter":x["letter"],"terms":list(x["terms"])} for x in ALPHABETICAL_INDEX]
