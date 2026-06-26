from sqlalchemy.orm import Mapped, mapped_column
from database.db import Base
from typing import Annotated

int_pk = Annotated[int, mapped_column(primary_key=True)]
duration = Annotated[int, mapped_column(nullable=True)]


class ScheduleModel(Base):
    __tablename__ = "schedules"

    id: Mapped[int_pk]
    user_id: Mapped[int]
    medicine: Mapped[str]
    periodicity: Mapped[int]
    duration: Mapped[duration]