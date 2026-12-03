import subprocess, json

spreadsheet_id = "1clcjj4gIruMLCxIed-3N6cGJUaqaYlQCvQS1aZL35eM"

header = [
    "Month",
    "Google: East (344-201-2546)",
    "Google: Brick (958-838-6807)",
    "Google: Unlinked (350-316-1166)",
    "Google Ads Total",
    "Meta: Sea Girt (1219422206571286)",
    "Meta: Brick Town (947079085996872)",
    "Meta: East Brunswick (634988968179362)",
    "Meta: Tinton Falls (792421050533636)",
    "Meta: Egg Harbor (1012298278019207)",
    "Meta Ads Total",
    "Combined Total"
]

rows = [
    ["May 2025", 16559.40, 16178.80, "N/A", "=SUM(B2:C2)", 441.63, 0.00, 0.00, 0.00, 0.00, "=SUM(F2:J2)", "=E2+K2"],
    ["Jun 2025", 16512.49, 15587.97, "N/A", "=SUM(B3:C3)", 684.81, 196.11, 0.00, 0.00, 0.00, "=SUM(F3:J3)", "=E3+K3"],
    ["Jul 2025", 16710.18, 14271.00, "N/A", "=SUM(B4:C4)", 619.46, 553.59, 550.67, 0.00, 0.00, "=SUM(F4:J4)", "=E4+K4"],
    ["Aug 2025", 17158.29, 13373.66, "N/A", "=SUM(B5:C5)", 887.84, 809.76, 903.50, 0.00, 0.00, "=SUM(F5:J5)", "=E5+K5"],
    ["Sep 2025", 17300.40, 13275.10, "N/A", "=SUM(B6:C6)", 1207.22, 2136.83, 1170.59, 0.00, 0.00, "=SUM(F6:J6)", "=E6+K6"],
    ["Oct 2025", 14871.90, 11606.58, "N/A", "=SUM(B7:C7)", 1362.55, 4705.96, 1189.87, 0.00, 0.00, "=SUM(F7:J7)", "=E7+K7"],
    ["Nov 2025", 17568.17, 11221.79, "N/A", "=SUM(B8:C8)", 1529.62, 5221.74, 1419.54, 0.00, 0.00, "=SUM(F8:J8)", "=E8+K8"],
    ["Total (May–Nov 2025)", "=SUM(B2:B8)", "=SUM(C2:C8)", "N/A", "=SUM(E2:E8)", "=SUM(F2:F8)", "=SUM(G2:G8)", "=SUM(H2:H8)", "=SUM(I2:I8)", "=SUM(J2:J8)", "=SUM(K2:K8)", "=E9+K9"]
]

data = [header] + rows

with open("transposed_payload.json", "w") as f:
    json.dump(data, f)

cmd = [
    "gog", "sheets", "update",
    spreadsheet_id,
    "Sheet1!A1:L9",
    "--values-json=@transposed_payload.json",
    "--input=USER_ENTERED",
    "--account", "mitchell@adaptingsocial.com",
    "-j"
]
res = subprocess.run(cmd, capture_output=True, text=True, check=True)
print("Updated values successfully:", res.stdout)
