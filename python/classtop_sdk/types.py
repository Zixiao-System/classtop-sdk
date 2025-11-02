"""
Type definitions for ClassTop plugin SDK
"""

from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from datetime import datetime


class Course(BaseModel):
    """Course information"""

    id: int = Field(..., description="Course ID")
    name: str = Field(..., description="Course name")
    teacher: str = Field(default="", description="Teacher name")
    location: str = Field(default="", description="Course location")
    color: str = Field(default="#1976d2", description="Course color (hex)")
    note: str = Field(default="", description="Additional notes")

    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "name": "Mathematics",
                "teacher": "Dr. Smith",
                "location": "Room 101",
                "color": "#1976d2",
                "note": "Bring calculator",
            }
        }


class ScheduleEntry(BaseModel):
    """Schedule entry information"""

    id: int = Field(..., description="Schedule entry ID")
    course_id: int = Field(..., description="Associated course ID")
    day_of_week: int = Field(..., ge=1, le=7, description="Day of week (1=Monday, 7=Sunday)")
    start_time: str = Field(..., pattern=r"^\d{2}:\d{2}$", description="Start time (HH:MM)")
    end_time: str = Field(..., pattern=r"^\d{2}:\d{2}$", description="End time (HH:MM)")
    weeks: List[int] = Field(default_factory=list, description="Applicable week numbers")

    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "course_id": 1,
                "day_of_week": 1,
                "start_time": "08:00",
                "end_time": "09:40",
                "weeks": [1, 2, 3, 4, 5],
            }
        }


class PluginMetadata(BaseModel):
    """Plugin metadata from plugin.yaml"""

    id: str = Field(..., description="Unique plugin identifier")
    name: str = Field(..., description="Plugin display name")
    version: str = Field(..., description="Plugin version")
    author: str = Field(..., description="Plugin author")
    description: str = Field(default="", description="Plugin description")
    homepage: Optional[str] = Field(None, description="Plugin homepage URL")
    language: str = Field(default="python", description="Plugin language (python/cpp)")

    class Config:
        json_schema_extra = {
            "example": {
                "id": "com.example.myplugin",
                "name": "My Plugin",
                "version": "1.0.0",
                "author": "developer@example.com",
                "description": "An example plugin",
                "language": "python",
            }
        }


class PluginConfig(BaseModel):
    """Plugin configuration"""

    metadata: PluginMetadata
    dependencies: Dict[str, Any] = Field(default_factory=dict)
    permissions: List[str] = Field(default_factory=list)
    privileged_permissions: List[str] = Field(default_factory=list)
    certificate: Optional[Dict[str, Any]] = None
    ipc: Optional[Dict[str, Any]] = None


class WeekInfo(BaseModel):
    """Current week information"""

    week: int = Field(..., description="Current week number")
    calculation_mode: str = Field(..., description="Week calculation mode (auto/manual)")
    semester_start_date: Optional[str] = Field(None, description="Semester start date (YYYY-MM-DD)")


class EventData(BaseModel):
    """Event data structure"""

    event_name: str = Field(..., description="Event name")
    data: Dict[str, Any] = Field(default_factory=dict, description="Event data payload")
    timestamp: float = Field(default_factory=lambda: datetime.now().timestamp(), description="Event timestamp")
    source: str = Field(default="system", description="Event source")


class PluginState(BaseModel):
    """Plugin state information"""

    enabled: bool = Field(default=False, description="Whether plugin is enabled")
    loaded: bool = Field(default=False, description="Whether plugin is loaded")
    version: str = Field(..., description="Plugin version")
    last_enabled: Optional[float] = Field(None, description="Last enable timestamp")
    last_disabled: Optional[float] = Field(None, description="Last disable timestamp")
    error_message: Optional[str] = Field(None, description="Last error message if any")
