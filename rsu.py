# Input data
usd_to_inr = 85.470085

event = {
    "released": 21,
    "withheld": 8,
    "tax_usd": 1465.28
}

# Calculate RSU
def calculate_rsu(event):
    fmv_per_share_usd = event["tax_usd"] / event["withheld"]
    total_fmv_usd = event["released"] * fmv_per_share_usd
    total_fmv_inr = total_fmv_usd * usd_to_inr
    tax_inr = event["tax_usd"] * usd_to_inr
    return {
        "FMV per share (USD)": round(fmv_per_share_usd, 2),
        "Total FMV (USD)": round(total_fmv_usd, 2),
        "Total FMV (INR)": round(total_fmv_inr),
        "Tax Withheld (INR)": round(tax_inr)
    }

event_result = calculate_rsu(event)
print("RSU Event 1:", event_result)
print("FMV (INR):", event_result["Total FMV (INR)"])