"""Reference framework inventory; mapping is not endorsement or regulatory approval."""
STANDARDS = {
    "international_references": [
        "UNESCO International Standard Classification of Education (ISCED)",
        "UNESCO International Standard Classification of Education: Fields of Education and Training (ISCED-F)",
        "UNESCO Global Convention on Recognition of Qualifications concerning Higher Education",
        "ILO International Standard Classification of Occupations (ISCO-08) as an occupational cross-reference, not an education taxonomy",
        "UN Sustainable Development Goal 4 (SDG 4)"
    ],
    "bharat_references": [
        "National Education Policy 2020 (NEP 2020)",
        "National Curriculum Framework references (NCF)",
        "NCERT and school curriculum references",
        "CBSE, CISCE and State/UT board references",
        "NIOS open schooling references",
        "UGC higher education references",
        "AICTE technical education references",
        "NCTE teacher education references",
        "NCVET and NSQF references",
        "NMC, DCI, INC, PCI and allied-health authority references where relevant"
    ],
    "usage_note": "Framework names are classification and mapping references only. They do not establish current legal status, recognition, accreditation, equivalence or regulatory approval. Verify the applicable authority, version and jurisdiction before relying on them."
}
def get_standards(): return {**STANDARDS, "international_references": list(STANDARDS["international_references"]), "bharat_references": list(STANDARDS["bharat_references"])}
