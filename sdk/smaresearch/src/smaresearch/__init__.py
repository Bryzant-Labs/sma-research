"""Official Python SDK & MCP client for the SMA Research Platform (https://sma-research.info)."""

from .client import SMAResearchClient, SMAResearchError, validate_orcid

__all__ = ["SMAResearchClient", "SMAResearchError", "validate_orcid"]
__version__ = "0.2.0"
