from pydantic import BaseModel


class ScheduleSchema(BaseModel):
    user_id: int
    medicine: str
    periodicity: int
    duration: int | None


class ScheduleIDSchema(BaseModel):
    id: int