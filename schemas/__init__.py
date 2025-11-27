"""Schemas package - DTOs for API requests and responses"""

from .lead import LeadBase, LeadCreate, LeadUpdate, LeadResponse
from .source import SourceCreate, SourceUpdate, SourceResponse
from .contact import ContactCreate, ContactResponse, ContactDistributionItem, OperatorSourceDistribution
from .operator import OperatorCreate, OperatorUpdate, OperatorResponse

from .source_config import OperatorSourceItem, SourceConfigUpdate, OperatorSourceResponse

__all__ = [
    # Lead
    "LeadBase",
    "LeadCreate",
    "LeadUpdate",
    "LeadResponse",
    # Source
    "SourceCreate",
    "SourceUpdate",
    "SourceResponse",
    # Contact
    "ContactCreate",
    "ContactResponse",
    "ContactDistributionItem",
    "OperatorSourceDistribution",
    # Operator
    "OperatorCreate",
    "OperatorUpdate",
    "OperatorResponse",
    # OperatorWeight
    "OperatorWeightCreate",
    "OperatorWeightUpdate",
    "OperatorWeightResponse",
    # Source Config
    "OperatorSourceItem",
    "SourceConfigUpdate",
    "OperatorSourceResponse",
]
