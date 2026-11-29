"""Curated, source-backed global sports taxonomy and Bharat federation snapshot.

The 53 federation records are a historical government-recognition snapshot:
last recognised as of 2025-12-31, reported to Rajya Sabha on 2026-02-05.
They are not a claim that every federation remains recognised today.
"""
from __future__ import annotations

from copy import deepcopy
from typing import Any

SOURCE = {
    "source_id": "IN_MOYAS_RSJ_Q799_2026",
    "publisher": "Government of India, Ministry of Youth Affairs and Sports",
    "document": "Rajya Sabha Unstarred Question No. 799: Recognition of National Sports Federations",
    "published_on": "2026-02-05",
    "data_effective_date": "2025-12-31",
    "url": "https://sansad.in/getFile/annex/270/AU799_GMm3Xg.pdf?source=pqars",
    "authority": "official_government_parliamentary_answer",
    "verification_status": "SOURCE_VERIFIED",
    "scope_note": "53 NSFs last recognised as on 2025-12-31; annual recognition can change.",
}

SPORT_CATEGORIES = (
    {"id": "TEAM_SPORTS", "name": "Team sports"},
    {"id": "INDIVIDUAL_SPORTS", "name": "Individual sports"},
    {"id": "RACKET_AND_NET_SPORTS", "name": "Racket and net sports"},
    {"id": "COMBAT_AND_MARTIAL_SPORTS", "name": "Combat and martial sports"},
    {"id": "AQUATIC_AND_WATER_SPORTS", "name": "Aquatic and water sports"},
    {"id": "ENDURANCE_AND_ATHLETICS", "name": "Endurance and athletics"},
    {"id": "PRECISION_AND_TARGET_SPORTS", "name": "Precision and target sports"},
    {"id": "MIND_AND_SKILL_SPORTS", "name": "Mind and skill sports"},
    {"id": "ADAPTIVE_AND_INCLUSIVE_SPORTS", "name": "Adaptive and inclusive sports"},
    {"id": "TRADITIONAL_AND_INDIGENOUS_SPORTS", "name": "Traditional and indigenous sports"},
    {"id": "MOTOR_AND_ACTION_SPORTS", "name": "Motor and action sports"},
    {"id": "MULTISPORT_AND_COMBINED", "name": "Multisport and combined disciplines"},
)

# IOC terminology: sport -> discipline -> event. This is a classification model,
# not a claim that every listed sport is an Olympic sport.
CLASSIFICATION_LEVELS = ("sport", "discipline", "event")

# Each record reflects the exact federation/disciplines and affiliation fields
# in the cited parliamentary annexure. No contact details or current live status
# are inferred.
_INDIA_NSF_ROWS = (
    ("all_india_chess_federation", "All India Chess Federation", "Chess", False, "yes"),
    ("all_india_football_federation", "All India Football Federation", "Football", True, "yes"),
    ("all_india_sports_council_for_deaf", "All India Sports Council for Deaf", "Sport among deaf athletes", False, "yes"),
    ("all_india_tennis_association", "All India Tennis Association", "Tennis", True, "yes"),
    ("amateur_kabaddi_federation_of_india", "Amateur Kabaddi Federation of India", "Kabaddi", True, "yes"),
    ("amateur_soft_tennis_federation_of_india", "Amateur Soft Tennis Federation of India", "Soft Tennis", False, "yes"),
    ("archery_association_of_india", "Archery Association of India", "Archery", True, "yes"),
    ("athletics_federation_of_india", "Athletics Federation of India", "Athletics", True, "yes"),
    ("atya_patya_federation_of_india", "Atya Patya Federation of India", "Atya Patya", False, "no_if_exists_asian_federation"),
    ("badminton_association_of_india", "Badminton Association of India", "Badminton", True, "yes"),
    ("ball_badminton_federation_of_india", "Ball Badminton Federation of India", "Ball Badminton", False, "no_if_exists_asian_federation"),
    ("basketball_federation_of_india", "Basketball Federation of India", "Basketball", True, "yes"),
    ("billiards_snookers_federation_of_india", "Billiards & Snookers Federation of India", "Billiards & Snookers", False, "yes"),
    ("boxing_federation_of_india", "Boxing Federation of India", "Boxing", True, "yes"),
    ("bridge_federation_of_india", "Bridge Federation of India", "Bridge", False, "yes"),
    ("cycling_federation_of_india", "Cycling Federation of India", "Cycling", True, "yes"),
    ("fencing_association_of_india", "Fencing Association of India", "Fencing", True, "yes"),
    ("gymnastics_federation_of_india", "Gymnastics Federation of India", "Gymnastics", True, "yes"),
    ("hockey_india", "Hockey India", "Hockey", True, "yes"),
    ("indian_golf_union", "Indian Golf Union", "Golf", True, "yes"),
    ("indian_kayaking_canoeing_association", "Indian Kayaking & Canoeing Association", "Kayaking & Canoeing", True, "yes"),
    ("indian_pencak_silat_federation", "Indian Pencak Silat Federation", "PencakSilat", False, "yes"),
    ("indian_pickleball_association", "Indian Pickleball Association", "Pickleball", False, "yes"),
    ("indian_polo_association", "Indian Polo Association", "Polo", False, "yes"),
    ("indian_rugby_football_union", "Indian Rugby Football Union", "Rugby", True, "yes"),
    ("indian_triathlon_federation", "Indian Triathlon Federation", "Triathlon", True, "yes"),
    ("indian_weightlifting_federation", "Indian Weightlifting Federation", "Weightlifting", True, "yes"),
    ("kho_kho_federation_of_india", "Kho-Kho Federation of India", "Kho-Kho", False, "yes"),
    ("kifi_association", "KIFI Association", "Kudo", False, "yes"),
    ("korfball_federation_of_india", "Korfball Federation of India", "Korfball", False, "yes"),
    ("national_rifle_association_of_india", "National Rifle Association of India", "Rifle", True, "yes"),
    ("netball_federation_of_india", "Netball Federation of India", "Netball", True, "yes"),
    ("paralympic_committee_of_india", "Paralympic Committee of India", "Para-sport", False, "yes"),
    ("roll_ball_federation_of_india", "Roll Ball Federation of India", "Roll Ball", False, "yes"),
    ("roller_skating_federation_of_india", "Roller Skating Federation of India", "Roller Skating", False, "yes"),
    ("rowing_federation_of_india", "Rowing Federation of India", "Rowing", True, "yes"),
    ("school_games_federation_of_india", "School Games Federation of India", "School Games", False, "yes"),
    ("sepaktakraw_federation_of_india", "Sepaktakraw Federation of India", "Sepaktakraw", False, "yes"),
    ("shooting_ball_federation_of_india", "Shooting Ball Federation of India", "Shooting Ball", False, "yes"),
    ("special_olympics_bharat", "Special Olympics Bharat", "Sports for persons with Intellectual Disabilities", False, "yes"),
    ("squash_racket_federation_of_india", "Squash Racket Federation of India", "Squash Racket", True, "yes"),
    ("surfing_federation_of_india", "Surfing Federation of India", "Surfing", False, "yes"),
    ("swimming_federation_of_india", "Swimming Federation of India", "Swimming", True, "yes"),
    ("table_tennis_federation_of_india", "Table Tennis Federation of India", "Table Tennis", True, "yes"),
    ("tennikoit_federation_of_india", "Tennikoit Federation of India", "Tennikoit", False, "yes"),
    ("tennis_ball_cricket_federation_of_india", "Tennis Ball Cricket Federation of India", "Tennis Ball Cricket", False, "yes"),
    ("tug_of_war_federation_of_india", "Tug of War Federation of India", "Tug of War", False, "yes"),
    ("volleyball_federation_of_india_interim_body", "Volleyball Federation of India (Interim Body)", "Volleyball", True, "no"),
    ("wako_india_kickboxing_federation", "Wako India Kickboxing Federation", "Kickboxing", False, "yes"),
    ("wrestling_federation_of_india", "Wrestling Federation of India", "Wrestling", True, "yes"),
    ("wushu_association_of_india", "Wushu Association of India", "Wushu", True, "yes"),
    ("yachting_association_of_india", "Yachting Association of India", "Yachting", False, "yes"),
    ("yogasana_bharat", "Yogasana Bharat", "Yogasana", False, "yes"),
)

INDIA_RECOGNISED_NATIONAL_SPORTS_FEDERATIONS = tuple(
    {
        "id": federation_id,
        "name": name,
        "discipline": discipline,
        "country_code": "IN",
        "recognition_snapshot": "LAST_RECOGNISED_AS_OF_2025-12-31",
        "ioa_affiliated": ioa_affiliated,
        "international_federation_affiliation": international_affiliation,
        "source_id": SOURCE["source_id"],
        "verification_status": "SOURCE_VERIFIED",
    }
    for federation_id, name, discipline, ioa_affiliated, international_affiliation
    in _INDIA_NSF_ROWS
)

def get_sport_categories() -> list[dict[str, str]]:
    return deepcopy(list(SPORT_CATEGORIES))

def get_india_nsf_snapshot() -> list[dict[str, Any]]:
    return deepcopy(list(INDIA_RECOGNISED_NATIONAL_SPORTS_FEDERATIONS))

def get_catalog() -> dict[str, Any]:
    return {
        "ecosystem_id": "GLOBAL_SPORTS_CORE",
        "classification_levels": list(CLASSIFICATION_LEVELS),
        "sport_categories": get_sport_categories(),
        "india_nsf_snapshot": get_india_nsf_snapshot(),
        "sources": deepcopy([SOURCE]),
        "counts": {
            "sport_categories": len(SPORT_CATEGORIES),
            "india_nsf_snapshot": len(INDIA_RECOGNISED_NATIONAL_SPORTS_FEDERATIONS),
        },
    }
