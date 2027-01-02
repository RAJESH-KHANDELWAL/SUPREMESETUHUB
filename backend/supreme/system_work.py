"""Build advisory work plans from registered system names, without external actions."""
import json
from pathlib import Path
from typing import Literal, NamedTuple

from pydantic import BaseModel, Field


class Domain(NamedTuple):
    service: str
    question: str
    inputs: tuple[str, ...]
    source: str
    destination: str
    item: str
    owner: str
    outcome: str


DOMAINS = {
    "SUPREME": Domain("Cross-team consulting", "Which outcome needs more than one team?",
                      ("goal", "constraints", "teams"), "intake desk", "specialist team",
                      "prioritized brief", "case lead", "all teams agree on one delivery plan"),
    "GLOBAL": Domain("Market expansion", "Which market and language should we pilot?",
                     ("home market", "target market", "language"), "home team", "local partner",
                     "localized offer", "market lead", "local reviewer accepts the pilot offer"),
    "CODE": Domain("Software delivery", "What behavior should change?",
                   ("repository", "change request", "test case"), "developer", "reviewer",
                   "patch and test results", "maintainer", "review passes and tests reproduce the fix"),
    "WEB": Domain("Website enquiries", "What should happen after a visitor submits a form?",
                  ("site", "form", "contact channel"), "website form", "enquiry desk",
                  "consented enquiry", "support lead", "a test enquiry reaches the intended inbox once"),
    "DATA": Domain("Data quality", "Which decision needs reliable records?",
                   ("dataset", "schema", "quality rule"), "source table", "reporting table",
                   "validated records", "data steward", "row totals and rejected records reconcile"),
    "AI": Domain("Assisted tasks", "Which task needs human review before use?",
                 ("task", "approved examples", "evaluation criteria"), "model", "human reviewer",
                 "draft response", "quality lead", "reviewer records a decision against each criterion"),
    "APP": Domain("App onboarding", "Where do users leave the first-use journey?",
                  ("platform", "user journey", "test device"), "app screen", "account service",
                  "signup request", "product lead", "test user completes onboarding on the target device"),
    "CLOUD": Domain("Cloud migration", "Which workload can move within budget?",
                    ("workload", "region", "budget"), "current environment", "cloud staging",
                    "migration package", "cloud lead", "staging checks and rollback rehearsal pass within budget"),
    "BUSINESS": Domain("Sales consulting", "Where do qualified enquiries stop progressing?",
                       ("offer", "customer segment", "sales stage"), "enquiry desk", "sales advisor",
                       "qualified lead", "sales lead", "each lead has a recorded follow-up or closure reason"),
    "API": Domain("Service integration", "Which request and response must both services support?",
                  ("contract", "sample request", "expected response"), "client", "provider",
                  "contract-defined request", "integration lead", "sample response matches the contract"),
    "SERVER": Domain("Server operations", "Which service must recover after an outage?",
                     ("host", "service", "recovery target"), "server monitor", "on-call team",
                     "availability alert", "operator", "a recovery drill meets the target"),
    "SECURITY": Domain("Access review", "Who needs access and who can approve it?",
                       ("resource", "role", "access policy"), "requester", "approver",
                       "access request", "access reviewer", "each decision has a reason and review date"),
    "KNOWLEDGE": Domain("Learning and guidance", "What should the learner be able to do?",
                        ("topic", "skill level", "learning goal"), "learner", "mentor",
                        "learning brief", "mentor", "learner demonstrates the target skill"),
    "DIGITAL": Domain("Campaign planning", "Which audience action will measure success?",
                      ("audience", "channel", "conversion goal"), "campaign", "landing page",
                      "campaign reference", "campaign lead", "test conversion retains its campaign reference"),
    "TECHNOLOGY": Domain("Tool selection", "Which workflow needs a better tool?",
                         ("workflow", "requirements", "budget"), "process owner", "technical evaluator",
                         "requirements brief", "technology advisor", "pilot meets mandatory requirements within budget"),
}

STAGES = {
    "BASE": "Check prerequisites before setup",
    "SETU": "Specify what moves between two parties",
    "HUB": "Assign responsibility and review the result",
}


def work_catalog():
    registry = json.loads(Path(__file__).with_name("system_naming_registry.json").read_text(encoding="utf-8"))
    catalog = {}
    for row in registry["systems"]:
        domain, *stages = row["name"].split()
        catalog[row["name"]] = {
            "domain": domain,
            "service": DOMAINS[domain].service,
            "stages": stages,
            "consultation": DOMAINS[domain].question,
            "required": list(DOMAINS[domain].inputs) if "BASE" in stages else [],
            "role": row["role"],
        }
    return catalog


class WorkRequest(BaseModel, extra="forbid", str_strip_whitespace=True):
    domain: str = Field(min_length=1, max_length=50)
    audience: Literal["PERSON", "BUSINESS"]
    market: str = Field(min_length=1, max_length=100)
    goal: str = Field(min_length=1, max_length=500)
    prepare: bool = False
    connect: bool = False
    manage: bool = False
    available: set[str] = Field(default_factory=set, max_length=20)


def plan_work(request: WorkRequest):
    """Select only requested stages. Availability is self-reported, never verified."""
    domain = request.domain.upper()
    stages = [key for key, enabled in (
        ("BASE", request.prepare), ("SETU", request.connect), ("HUB", request.manage)
    ) if enabled]
    name = " ".join([domain, *stages])
    entry = work_catalog().get(name)
    if domain not in DOMAINS or not stages or not entry:
        raise ValueError("Choose a registered domain and at least one supported task")
    spec = DOMAINS[domain]
    available = {key.strip().lower() for key in request.available}
    if available.difference(entry["required"]):
        raise ValueError("Use only prerequisite labels listed for this system")
    missing = [key for key in entry["required"] if key not in available]
    steps = []
    if request.prepare:
        steps.append({"stage": "BASE", "missing": missing, "required": entry["required"]})
    if request.connect:
        steps.append({"stage": "SETU", "from": spec.source, "to": spec.destination,
                      "transfer": spec.item, "blocked_by": missing})
    if request.manage:
        steps.append({"stage": "HUB", "suggested_owner": spec.owner, "accept_when": spec.outcome,
                      "review": "Resolve prerequisites" if missing else "Check outcome with requester"})
    checklist = ["Confirm local language and support hours for " + request.market]
    if request.audience == "BUSINESS":
        checklist.append("Identify the decision maker, budget and success measure")
    else:
        checklist.append("Confirm the person's preferred support channel and availability")
    return {
        "system": name, "service": spec.service, "market": request.market,
        "audience": request.audience, "goal": request.goal,
        "consultation": spec.question, "review_checklist": checklist,
        "confirm_with": "requester" if request.audience == "PERSON" else "business decision maker",
        "steps": steps, "status": "NEEDS_INPUT" if missing else "FOR_REVIEW",
        "live": False,
    }
