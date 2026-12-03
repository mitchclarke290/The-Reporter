import subprocess, json

spreadsheet_id = "1clcjj4gIruMLCxIed-3N6cGJUaqaYlQCvQS1aZL35eM"

data = [
    ["Platform", "Account Name", "Account ID", "May 2025", "Jun 2025", "Jul 2025", "Aug 2025", "Sep 2025", "Oct 2025", "Nov 2025", "Total (May–Nov 2025)"],
    ["Google Ads", "Auto Image- East", "344-201-2546", 16559.40, 16512.49, 16710.18, 17158.29, 17300.40, 14871.90, 17568.17, 116680.83],
    ["Google Ads", "Auto Image- Brick", "958-838-6807", 16178.80, 15587.97, 14271.00, 13373.66, 13275.10, 11606.58, 11221.79, 95514.90],
    ["Google Ads", "Auto Image (Unlinked)", "350-316-1166", "N/A", "N/A", "N/A", "N/A", "N/A", "N/A", "N/A", "N/A"],
    ["Google Ads Total", "", "", "=SUM(D2:D4)", "=SUM(E2:E4)", "=SUM(F2:F4)", "=SUM(G2:G4)", "=SUM(H2:H4)", "=SUM(I2:I4)", "=SUM(J2:J4)", "=SUM(K2:K4)"],
    ["", "", "", "", "", "", "", "", "", "", ""],
    ["Meta Ads", "Auto Image Sea Girt | Evolution Auto Spa", "1219422206571286", 441.63, 684.81, 619.46, 887.84, 1207.22, 1362.55, 1529.62, 6733.13],
    ["Meta Ads", "Auto Image | Tinton Falls", "792421050533636", 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00],
    ["Meta Ads", "Auto Image | Egg Harbor", "1012298278019207", 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00],
    ["Meta Ads", "Auto Image | Brick Town", "947079085996872", 0.00, 196.11, 553.59, 809.76, 2136.83, 4705.96, 5221.74, 13623.99],
    ["Meta Ads", "Auto Image | East Brunswick", "634988968179362", 0.00, 0.00, 550.67, 903.50, 1170.59, 1189.87, 1419.54, 5234.17],
    ["Meta Ads Total", "", "", "=SUM(D7:D11)", "=SUM(E7:E11)", "=SUM(F7:F11)", "=SUM(G7:G11)", "=SUM(H7:H11)", "=SUM(I7:I11)", "=SUM(J7:J11)", "=SUM(K7:K11)"],
    ["", "", "", "", "", "", "", "", "", "", ""],
    ["Combined Grand Total", "All Active Accounts", "", "=D5+D12", "=E5+E12", "=F5+F12", "=G5+G12", "=H5+H12", "=I5+I12", "=J5+J12", "=K5+K12"]
]

with open("sheet_payload.json", "w") as f:
    json.dump(data, f)

cmd = [
    "gog", "sheets", "update",
    spreadsheet_id,
    "Sheet1!A1:K14",
    "--values-json=@sheet_payload.json",
    "--input=USER_ENTERED",
    "--account", "mitchell@adaptingsocial.com",
    "-j"
]
res = subprocess.run(cmd, capture_output=True, text=True, check=True)
print("Updated values successfully:", res.stdout)
