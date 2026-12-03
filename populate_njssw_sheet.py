import subprocess, json

spreadsheet_id = "1E1srcWC5lrjm_CE4TUn4G6d27ZMJN_mq5hwnDj1_dlk"

# Define Sheet Layout
table_data = [
    ["NJ SPORTS, SPINE, & WELLNESS — SERVICE REALLOCATION & PROJECTION MODEL", "", "", "", "", ""],
    ["Google Ads Account: 273-959-2523 | Prepared: November 2026", "", "", "", "", ""],
    ["", "", "", "", "", ""],
    ["CURRENT BASELINE (October 2026 Actuals)", "", "", "", "", ""],
    ["Service Line / Campaign Component", "Monthly Spend", "Conversions", "CPA (Cost/Conv)", "Avg CPC", "Strategic Status"],
    ["Physical Therapy (Search Ad Groups)", 5318.76, 29.64, "=B6/C6", 14.15, "Keep Fully Funded; Integrate OT Messaging"],
    ["Chiropractic Care (Search)", 797.17, 8.83, "=B7/C7", 11.39, "Scale Focus & Budget"],
    ["Podiatry / Foot & Ankle (Search)", 767.22, 12.17, "=B8/C8", 6.79, "High Efficiency; Scale to 2x-3x"],
    ["Primary Care (Search)", 718.77, 11.00, "=B9/C9", 7.65, "Doctor Booked; Cap at $500/mo"],
    ["Pain Management (Search)", 729.73, 4.60, "=B10/C10", 9.36, "High CPA; Pause & Reallocate"],
    ["Sports Recovery (Search)", 124.17, 1.50, "=B11/C11", 17.74, "Low Volume; Pause & Reallocate"],
    ["Occupational Therapy (Search)", 44.95, 0.00, 0.00, 11.24, "Negligible Volume; Fold into PT Ads"],
    ["Search Services Subtotal", "=SUM(B6:B12)", "=SUM(C6:C12)", "=B13/C13", "", ""],
    ["Branding Search (Homepage)", 444.21, 125.11, "=B14/C14", 1.50, "Maintain Steady"],
    ["Performance Max (All Services)", 5852.12, 322.27, "=B15/C15", 5.23, "Maintain Steady; Pause PC Asset Group"],
    ["Local Services Ads (LSA System)", 1363.98, 50.15, "=B16/C16", 3.18, "Maintain High-Intent Direct Calls"],
    ["Total Account Baseline", "=B13+B14+B15+B16", "=C13+C14+C15+C16", "=B17/C17", "", ""],
    ["", "", "", "", "", ""],
    ["SCENARIO 1: BUDGET-NEUTRAL REALLOCATION (Zero New Budget; Doubles Podiatry)", "", "", "", "", ""],
    ["Service Line / Campaign Component", "Proposed Spend", "Projected Conv", "Expected CPA", "Spend Delta", "Strategic Action"],
    ["Physical Therapy (Search)", 5318.76, 30.50, 174.39, 0.00, "Maintain 100% budget; add dual PT/OT ad copy"],
    ["Chiropractic Care (Search)", 1132.01, 12.50, 90.56, 334.84, "+42% budget boost; absorbs partial freed funds"],
    ["Podiatry / Foot & Ankle (Search)", 1550.00, 24.00, 64.58, 782.78, "+102% budget boost; DOUBLES conversions"],
    ["Primary Care (Search - Dedicated)", 500.00, 7.50, 66.67, -218.77, "Isolated campaign; hard cap at $500/mo ($16.40/day)"],
    ["Pain Management (Search)", 0.00, 0.00, 0.00, -729.73, "PAUSED: 100% of funds reallocated to Podiatry/Chiro"],
    ["Sports Recovery (Search)", 0.00, 0.00, 0.00, -124.17, "PAUSED: 100% of funds reallocated to Podiatry/Chiro"],
    ["Occupational Therapy (Search)", 0.00, 0.00, 0.00, -44.95, "PAUSED: Ad group paused; promoted via PT ads"],
    ["Search Services Subtotal", "=SUM(B21:B27)", "=SUM(C21:C27)", "=B28/C28", "=SUM(E21:E27)", "Net Zero Budget Change on Search"],
    ["Branding Search (Homepage)", 444.21, 125.11, "=B29/C29", 0.00, "Unchanged"],
    ["Performance Max (All Services)", 5852.12, 322.27, "=B30/C30", 0.00, "Unchanged; pause Primary Care asset group"],
    ["Local Services Ads (LSA System)", 1363.98, 50.15, "=B31/C31", 0.00, "Unchanged"],
    ["Total Account - Scenario 1", "=B28+B29+B30+B31", "=C28+C29+C30+C31", "=B32/C32", "=SUM(E21:E31)", "Total Monthly Budget Unchanged ($0 net new spend)"],
    ["", "", "", "", "", ""],
    ["SCENARIO 2: PODIATRY TRIPLING & EXPANSION PLAN (Adds $1,318/mo Incremental)", "", "", "", "", ""],
    ["Service Line / Campaign Component", "Proposed Spend", "Projected Conv", "Expected CPA", "Spend Delta", "Strategic Action"],
    ["Physical Therapy (Search)", 5318.76, 31.00, 171.57, 0.00, "Maintain 100% budget; add dual PT/OT ad copy"],
    ["Chiropractic Care (Search)", 1500.00, 16.50, 90.91, 702.83, "+88% budget increase; aggressively captures local search"],
    ["Podiatry / Foot & Ankle (Search)", 2500.00, 36.50, 68.49, 1732.78, "+226% budget increase; TRIPLES conversions to ~36/mo"],
    ["Primary Care (Search - Dedicated)", 500.00, 7.50, 66.67, -218.77, "Isolated campaign; hard cap at $500/mo"],
    ["Pain Management (Search)", 0.00, 0.00, 0.00, -729.73, "PAUSED: Reallocated to Podiatry"],
    ["Sports Recovery (Search)", 0.00, 0.00, 0.00, -124.17, "PAUSED: Reallocated to Podiatry"],
    ["Occupational Therapy (Search)", 0.00, 0.00, 0.00, -44.95, "PAUSED: Promoted via PT ads"],
    ["Search Services Subtotal", "=SUM(B36:B42)", "=SUM(C36:C42)", "=B43/C43", "=SUM(E36:E42)", "+$1,318/mo Net Search Increase"],
    ["Branding Search (Homepage)", 444.21, 125.11, "=B44/C44", 0.00, "Unchanged"],
    ["Performance Max (All Services)", 5852.12, 322.27, "=B45/C45", 0.00, "Unchanged"],
    ["Local Services Ads (LSA System)", 1363.98, 50.15, "=B46/C46", 0.00, "Unchanged"],
    ["Total Account - Scenario 2", "=B43+B44+B45+B46", "=C43+C44+C45+C46", "=B47/C47", "=SUM(E36:E46)", "+$1,318/mo Total Budget Increase (+8.2% total account spend)"]
]

with open("njssw_sheet_payload.json", "w") as f:
    json.dump(table_data, f)

cmd = [
    "gog", "sheets", "update",
    spreadsheet_id,
    "Sheet1!A1:F47",
    "--values-json=@njssw_sheet_payload.json",
    "--input=USER_ENTERED",
    "--account", "mitchell@adaptingsocial.com",
    "-j"
]
res = subprocess.run(cmd, capture_output=True, text=True, check=True)
print("Updated values successfully:", res.stdout)
