"""Fixed value sets shared by ticket models and schemas (REQ-007, REQ-010)."""

from enum import Enum


class TicketStatus(str, Enum):
    open = "open"
    in_progress = "in_progress"
    resolved = "resolved"


class TicketCategory(str, Enum):
    billing = "billing"
    outage = "outage"
    meter = "meter"
    general = "general"
