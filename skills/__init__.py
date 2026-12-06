from __future__ import annotations

from core.tools.base import Tool


def create_skill_tools(db, owner: str) -> list[Tool]:
    from skills.calendar import create_calendar_tools
    from skills.github import create_github_tools
    from skills.reminders import create_reminder_tools
    from skills.smart_home import create_smart_home_tools
    from skills.tsu_schedule import create_tsu_tools
    from skills.web_search import FetchUrlTool, WebSearchTool

    return [
        WebSearchTool(),
        FetchUrlTool(),
        *create_github_tools(),
        *create_reminder_tools(db, owner),
        *create_calendar_tools(),
        *create_smart_home_tools(),
        *create_tsu_tools(),
    ]
