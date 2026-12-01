def derive_clock(record):
    # threshold expiry_condition observation are comments only
    return {"state": "DERIVED", "next_check": None}
