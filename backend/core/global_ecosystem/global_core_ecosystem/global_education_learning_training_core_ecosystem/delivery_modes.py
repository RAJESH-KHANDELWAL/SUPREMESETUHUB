"""Delivery and participation modes."""
DELIVERY_MODES = [
    {
        "id": "in_person",
        "name": "In-person classroom or campus"
    },
    {
        "id": "online_synchronous",
        "name": "Live online instruction"
    },
    {
        "id": "online_asynchronous",
        "name": "Self-paced online learning"
    },
    {
        "id": "blended",
        "name": "Blended learning"
    },
    {
        "id": "hybrid_flexible",
        "name": "Hybrid flexible learning"
    },
    {
        "id": "distance_open",
        "name": "Open and distance learning"
    },
    {
        "id": "mobile_microlearning",
        "name": "Mobile and microlearning"
    },
    {
        "id": "work_based",
        "name": "Work-based and apprenticeship learning"
    },
    {
        "id": "community_based",
        "name": "Community-based learning"
    },
    {
        "id": "laboratory_studio",
        "name": "Laboratory studio and practical learning"
    },
    {
        "id": "field_based",
        "name": "Fieldwork and experiential learning"
    },
    {
        "id": "peer_collaborative",
        "name": "Peer and collaborative learning"
    },
    {
        "id": "self_directed",
        "name": "Self-directed learning"
    },
    {
        "id": "simulation_virtual",
        "name": "Simulation and virtual practice"
    }
]
def list_delivery_modes(): return [dict(x) for x in DELIVERY_MODES]
