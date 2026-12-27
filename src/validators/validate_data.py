import pandas as pd


def validate(df):
    checks = {
        "event_id missing": df["event_id"].isna(),
        "event_time missing": df["event_time"].isna(),
        "updated_at missing": df["updated_at"].isna(),
        "latitude invalid": ~df["latitude"].between(-90, 90),
        "longitude invalid": ~df["longitude"].between(-180, 180),
        "duplicate event_id": df["event_id"].notna() & df["event_id"].duplicated(),
    }

    reasons = pd.Series("", index=df.index)
    for reason, failed in checks.items():
        reasons[failed] += reason + "; "

    is_valid = reasons == ""
    valid = df[is_valid].copy()
    rejected = df[~is_valid].copy()
    rejected["reason"] = reasons[~is_valid]
    return valid, rejected