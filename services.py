from datetime import datetime
from models import Pass, PassType,Toll, TollBooth
from store import passes_store, toll_booth_stats, toll_pricing,tolls_store, toll_booths_store
from uuid import uuid4



class PassService:

    @staticmethod
    def get_active_pass(vehicle_number, toll_id):
        now = datetime.utcnow()
        for p in passes_store:
            if (
                p.vehicle_number == vehicle_number
                and p.toll_id == toll_id
                and p.valid_until >= now
                and (p.remaining_uses is None or p.remaining_uses > 0)
            ):
                return p
        return None

    @staticmethod
    def use_pass(pass_obj):
        if pass_obj.remaining_uses:
            pass_obj.remaining_uses -= 1


class TransactionService:

    @staticmethod
    def record_transaction(booth_id, amount):
        toll_booth_stats[booth_id]["vehicles_processed"] += 1
        toll_booth_stats[booth_id]["amount_collected"] += amount


class PricingService:

    @staticmethod
    def get_pricing(toll_id, vehicle_type):

        if toll_id not in tolls_store:
            raise ValueError("Toll not found")

        toll = tolls_store[toll_id]

        if vehicle_type not in toll.pricing:
            raise ValueError("Vehicle type pricing not configured")

        return toll.pricing[vehicle_type]


class TollService:

    @staticmethod
    def register_toll(name, pricing):
        toll_id = str(uuid4())

        toll = Toll(
            id=toll_id,
            name=name,
            pricing=pricing
        )

        tolls_store[toll_id] = toll
        return toll

    @staticmethod
    def register_booth(name, toll_id):

        if toll_id not in tolls_store:
            raise ValueError("Toll does not exist")

        booth = TollBooth.create(name, toll_id)

        toll_booths_store[booth.id] = booth
        return booth
