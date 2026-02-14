from enum import Enum
from datetime import datetime, timedelta
from pydantic import BaseModel
from uuid import uuid4
from typing import Dict


class VehicleType(str, Enum):
    TWO_WHEELER = "TWO_WHEELER"
    FOUR_WHEELER = "FOUR_WHEELER"


class PassType(str, Enum):
    SINGLE = "SINGLE"
    RETURN = "RETURN"
    WEEKLY = "WEEKLY"


class Pass(BaseModel):
    id: str
    vehicle_number: str
    vehicle_type: VehicleType
    toll_id: str
    pass_type: PassType
    valid_until: datetime
    remaining_uses: int | None  # None = unlimited
    price: float

    @staticmethod
    def create(vehicle_number, vehicle_type, toll_id, pass_type, price):
        now = datetime.utcnow()

        if pass_type == PassType.SINGLE:
            valid_until = now + timedelta(hours=1)
            remaining_uses = 1
        elif pass_type == PassType.RETURN:
            valid_until = now + timedelta(hours=24)
            remaining_uses = 2
        else:
            valid_until = now + timedelta(days=7)
            remaining_uses = None

        return Pass(
            id=str(uuid4()),
            vehicle_number=vehicle_number,
            vehicle_type=vehicle_type,
            toll_id=toll_id,
            pass_type=pass_type,
            valid_until=valid_until,
            remaining_uses=remaining_uses,
            price=price,
        )

class Toll(BaseModel):
    id: str
    name: str
    pricing: Dict


class TollBooth(BaseModel):
    id: str
    name: str
    toll_id: str

    @staticmethod
    def create(name: str, toll_id: str):
        return TollBooth(
            id=str(uuid4()),
            name=name,
            toll_id=toll_id
        )
