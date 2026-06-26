from fastapi import FastAPI, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from database.db import get_session
from database.models import ScheduleModel
from src.schema import ScheduleSchema, ScheduleIDSchema
from src.service import serv_create_schedule, get_next_takings

app = FastAPI()

@app.post(
    "/schedule",
    response_model=ScheduleIDSchema
)
async def create_schedule(
        data: ScheduleSchema,
        db_session: AsyncSession = Depends(get_session)
):
    schedule = ScheduleModel(**data.model_dump())
    db_session.add(schedule)
    await db_session.commit()
    await db_session.refresh(schedule)
    return {
        "id": schedule.id
    }


@app.get("/schedules")
async def get_schedules(
        user_id: int,
        db_session: AsyncSession = Depends(get_session)
) -> list:
    result = await db_session.execute(
        select(ScheduleModel.id)
        .where(
            ScheduleModel.user_id == user_id
        )
    )

    return [x[0] for x in result.all()]


@app.get("/schedule")
async def get_schedule(
        user_id: int,
        schedule_id: int,
        db_session: AsyncSession = Depends(get_session)
) -> dict:
    result = await db_session.execute(
        select(ScheduleModel)
        .where(
            ScheduleModel.id == schedule_id,
            ScheduleModel.user_id == user_id
        )
    )

    schedule = result.scalar_one()

    return {
        "id": schedule.id,
        "medicine": schedule.medicine,
        "takings": [
            x.strftime("%H:%M")
            for x in serv_create_schedule(
                schedule.periodicity
            )
        ]
    }


@app.get("/next_takings")
async def next_takings(
        user_id: int,
        db_session: AsyncSession = Depends(get_session)
) -> list:

    result = await db_session.execute(
        select(ScheduleModel)
        .where(
            ScheduleModel.user_id == user_id
        )
    )

    schedules = result.scalars().all()

    response = []

    for schedule in schedules:
        takings = get_next_takings(
            schedule.periodicity
        )

        if takings:
            response.append(
                {
                    "medicine": schedule.medicine,
                    "next": takings[0].strftime("%H:%M")
                }
            )

    return response