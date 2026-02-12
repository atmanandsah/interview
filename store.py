from collections import defaultdict

passes_store = []
tolls_store = {}
toll_booths_store = {}
toll_booth_stats = defaultdict(
    lambda: {"vehicles_processed": 0, "amount_collected": 0.0}
)

# Predefined toll pricing
toll_pricing = {
    "toll_1": {
        "TWO_WHEELER": {"SINGLE": 20, "RETURN": 30, "WEEKLY": 100},
        "FOUR_WHEELER": {"SINGLE": 50, "RETURN": 80, "WEEKLY": 300},
    }
}


