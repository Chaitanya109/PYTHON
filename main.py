import pandas as pd

claims = pd.read_csv("claims.csv")

results = []

for _, row in claims.iterrows():

    results.append({
        "user_id": row["user_id"],
        "image_paths": row["image_paths"],
        "user_claim": row["user_claim"],
        "claim_object": row["claim_object"],

        "evidence_standard_met": False,
        "evidence_standard_met_reason": "Image analysis not performed",

        "risk_flags": "none",

        "issue_type": "unknown",

        "object_part": "unknown",

        "claim_status": "not_enough_information",

        "claim_status_justification":
            "Baseline output. Damage could not be verified.",

        "supporting_image_ids": "none",

        "valid_image": True,

        "severity": "unknown"
    })

output_df = pd.DataFrame(results)

output_df.to_csv("output.csv", index=False)

print("output.csv generated successfully")