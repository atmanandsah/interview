from pydantic import BaseModel
from models import VehicleType, PassType
from typing import Dict

class EntryRequest(BaseModel):
    vehicle_number: str
    vehicle_type: VehicleType
    toll_id: str
    booth_id: str


class PurchasePassRequest(BaseModel):
    vehicle_number: str
    vehicle_type: VehicleType
    toll_id: str
    booth_id: str
    pass_type: PassType



class RegisterTollRequest(BaseModel):
    name: str
    pricing: Dict  # dynamic pricing config

class RegisterTollBoothRequest(BaseModel):
    name: str
    toll_id: str
