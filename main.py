from fastapi import FastAPI, HTTPException
from models import Pass
from schemas import EntryRequest, PurchasePassRequest,RegisterTollRequest, RegisterTollBoothRequest
from services import PassService, TransactionService, PricingService,TollService
from store import passes_store, toll_booth_stats,tolls_store, toll_booths_store




app = FastAPI(title="Toll Management Application")


@app.post("/vehicle/entry")
def vehicle_entry(request: EntryRequest):

    active_pass = PassService.get_active_pass(request.vehicle_number, request.toll_id)
    print("active_pass",active_pass)

    if active_pass:
        PassService.use_pass(active_pass)
        TransactionService.record_transaction(request.booth_id, 0)
        return {
            "message": "Valid pass found. Vehicle allowed.",
            "pass_details": active_pass,
        }


    # pricing = PricingService.get_pricing(request.toll_id, request.vehicle_type)

    return {"message": "No active pass found.", "available_passes": None}


@app.post("/vehicle/purchase")
def purchase_pass(request: PurchasePassRequest):

    pricing = PricingService.get_pricing(request.toll_id, request.vehicle_type)

    price = pricing[request.pass_type]

    new_pass = Pass.create(
        request.vehicle_number,
        request.vehicle_type,
        request.toll_id,
        request.pass_type,
        price,
    )

    passes_store.append(new_pass)

    TransactionService.record_transaction(request.booth_id, price)

    return {"message": "Pass purchased successfully", "pass_details": new_pass}


@app.get("/leaderboard")
def leaderboard():

    sorted_data = sorted(
        toll_booth_stats.items(), key=lambda x: x[1]["vehicles_processed"], reverse=True
    )

    return sorted_data

@app.post("/toll/register")
def register_toll(request: RegisterTollRequest):
    toll = TollService.register_toll(
        request.name,
        request.pricing
    )
    return {
        "message": "Toll registered successfully",
        "toll": toll
    }


@app.post("/booth/register")
def register_booth(request: RegisterTollBoothRequest):
    try:
        booth = TollService.register_booth(
            request.name,
            request.toll_id
        )
        return {
            "message": "Booth registered successfully",
            "booth": booth
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
