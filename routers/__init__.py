"""Routers package - centralized import for all API routers"""

from .leads import router as leads_router
from .operators import router as operators_router
from .sources import router as sources_router
from .contacts import router as contacts_router

__all__ = ["leads_router", "operators_router", "sources_router", "contacts_router"]
    