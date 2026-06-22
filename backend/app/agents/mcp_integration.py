"""MCP (Model Context Protocol) integration for external tool access."""
import json
from typing import Any, Dict, List, Optional, Callable
from pydantic import BaseModel, ConfigDict


class MCPTool(BaseModel):
    """MCP Tool definition."""
    model_config = ConfigDict(arbitrary_types_allowed=True)
    name: str
    description: str
    input_schema: Dict[str, Any]
    handler: Optional[Callable] = None


class MCPIntegration:
    """MCP server for exposing hiring tools to agents."""

    def __init__(self):
        self.tools: Dict[str, MCPTool] = {}
        self._register_tools()

    def _register_tools(self):
        """Register available MCP tools."""
        
        # Job database query tool
        self.register_tool(
            name="search_job_database",
            description="Search and retrieve job postings from database",
            input_schema={
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Search query for jobs"},
                    "filters": {"type": "object", "description": "Filter criteria"},
                },
                "required": ["query"],
            },
            handler=self._search_jobs,
        )

        # Candidate database query tool
        self.register_tool(
            name="search_candidates",
            description="Search candidate database by skills and experience",
            input_schema={
                "type": "object",
                "properties": {
                    "skills": {"type": "array", "items": {"type": "string"}},
                    "min_experience": {"type": "integer"},
                    "location": {"type": "string"},
                },
                "required": ["skills"],
            },
            handler=self._search_candidates,
        )

        # Email notification tool
        self.register_tool(
            name="send_notification",
            description="Send email notifications to candidates and recruiters",
            input_schema={
                "type": "object",
                "properties": {
                    "recipient": {"type": "string"},
                    "subject": {"type": "string"},
                    "template": {"type": "string"},
                    "data": {"type": "object"},
                },
                "required": ["recipient", "subject", "template"],
            },
            handler=self._send_notification,
        )

        # Interview scheduling tool
        self.register_tool(
            name="schedule_interview",
            description="Schedule interview meetings with candidates",
            input_schema={
                "type": "object",
                "properties": {
                    "candidate_id": {"type": "string"},
                    "job_id": {"type": "string"},
                    "date": {"type": "string", "format": "date-time"},
                    "duration_minutes": {"type": "integer"},
                },
                "required": ["candidate_id", "job_id", "date"],
            },
            handler=self._schedule_interview,
        )

    def register_tool(
        self,
        name: str,
        description: str,
        input_schema: Dict[str, Any],
        handler: Optional[Callable] = None,
    ):
        """Register a new MCP tool."""
        tool = MCPTool(
            name=name,
            description=description,
            input_schema=input_schema,
            handler=handler,
        )
        self.tools[name] = tool

    async def call_tool(self, tool_name: str, **kwargs) -> Dict[str, Any]:
        """Call an MCP tool."""
        if tool_name not in self.tools:
            return {"error": f"Tool {tool_name} not found"}

        tool = self.tools[tool_name]
        if tool.handler:
            try:
                result = await tool.handler(**kwargs)
                return {"success": True, "data": result}
            except Exception as e:
                return {"success": False, "error": str(e)}
        return {"error": f"Tool {tool_name} handler not implemented"}

    async def _search_jobs(self, query: str, filters: Optional[Dict] = None) -> List[Dict]:
        """Search job database."""
        # This would connect to actual database
        return [
            {
                "id": "job_001",
                "title": "Senior Python Engineer",
                "description": "Looking for senior Python engineer...",
            }
        ]

    async def _search_candidates(
        self, skills: List[str], min_experience: int = 0, location: Optional[str] = None
    ) -> List[Dict]:
        """Search candidate database."""
        return [
            {
                "id": "candidate_001",
                "name": "John Doe",
                "skills": skills,
                "experience_years": min_experience,
            }
        ]

    async def _send_notification(
        self, recipient: str, subject: str, template: str, data: Optional[Dict] = None
    ) -> Dict:
        """Send notification."""
        return {"sent": True, "recipient": recipient, "message_id": "msg_001"}

    async def _schedule_interview(
        self, candidate_id: str, job_id: str, date: str, duration_minutes: int = 60
    ) -> Dict:
        """Schedule interview."""
        return {
            "scheduled": True,
            "interview_id": "interview_001",
            "candidate_id": candidate_id,
            "date": date,
        }

    def get_tools_schema(self) -> List[Dict]:
        """Get OpenAPI-compatible schema for all tools."""
        return [
            {
                "name": tool.name,
                "description": tool.description,
                "input_schema": tool.input_schema,
            }
            for tool in self.tools.values()
        ]


def create_mcp_integration() -> MCPIntegration:
    """Factory function for MCP integration."""
    return MCPIntegration()
