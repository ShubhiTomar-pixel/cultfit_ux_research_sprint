import os
import json
import pandas as pd

IN_JSONL = "05_llm_tagging/responses.jsonl"   # <-- put your model outputs here
ENRICHED_JSONL = "00_data/enriched/cultfit_reviews_enriched.jsonl"
ENRICHED_CSV = "00_data/enriched/cultfit_reviews_enriched.csv"

os.makedirs("00_data/enriched", exist_ok=True)

# Taxonomies
sentiments = {"strong_negative","negative","neutral","positive","strong_positive"}
review_types = {"complaint","praise","suggestion","question","report","mixed"}
themes = {
    "performance","stability_crash","bug_glitch","onboarding_login","booking_scheduling",
    "payments_refunds","membership_subscription","pricing_value","notifications_reminders",
    "content_quality","personalization","discoverability_navigation","ui_ux","accessibility",
    "device_compatibility","location_gps","customer_support","logistics_fulfillment",
    "checkin_access_qr","play_sports_facilities","trainers_staff_experience","habit_motivation",
    "data_privacy","ads_promotions","other"
}
feature_areas = {
    "login_auth","otp_verification","center_discovery","class_booking","slot_availability",
    "waitlist","qr_checkin","home_workouts_video","workout_programs","streaks_gamification",
    "reminders","payments_upi","payments_cards","refunds","cultpass_membership","playpass_sports",
    "coaching_trainers","cultsport_orders_returns","order_tracking","profile_kys","notifications",
    "search","filters_sort","app_update","other"
}
actionability = {"bug","usability_issue","feature_request","content_feedback","service_issue","policy_pricing","praise","other"}
severity = {"blocker","high","medium","low"}
emotions = {"frustration","anger","disappointment","confusion","annoyance","anxiety","distrust","sadness","surprise_positive","delight","satisfaction","motivation","gratitude","indifference"}
fix_cats = {"engineering_android","engineering_ios","engineering_backend","app_performance","design_ux","design_ui","copy_content","product_policy_pricing","ops_support","ops_logistics","training_coaches","data_infrastructure","unknown"}

def norm_scalar(val, allowed, default):
    if not isinstance(val, str):
        return default
    v = val.strip().lower()
    return v if v in allowed else default

def norm_list(vals, allowed):
    if not isinstance(vals, list):
        return []
    out = []
    for x in vals:
        if isinstance(x, str):
            v = x.strip().lower()
            if v in allowed:
                out.append(v)
    return sorted(list(set(out)))

def safe_str(x):
    if x is None:
        return ""
    return str(x)

# Read model outputs, validate & normalize
rows = []
with open(IN_JSONL, "r", encoding="utf-8") as f_in, \
     open(ENRICHED_JSONL, "w", encoding="utf-8") as f_out:

    for line in f_in:
        line = line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except Exception:
            continue

        # Minimal schema guards
        review_id = safe_str(obj.get("review_id",""))
        metadata = obj.get("metadata", {}) or {}
        analysis = obj.get("analysis", {}) or {}
        review_text = safe_str(obj.get("review_text",""))

        # Normalize analysis fields
        is_target = bool(analysis.get("is_about_target_product", False))
        rt = norm_scalar(analysis.get("review_type",""), review_types, "complaint")
        sent = norm_scalar(analysis.get("sentiment_type",""), sentiments, "neutral")
        th = norm_list(analysis.get("themes", []), themes)
        fa = norm_list(analysis.get("feature_areas", []), feature_areas)
        act = norm_scalar(analysis.get("actionability",""), actionability, "other")
        sev = norm_scalar(analysis.get("severity",""), severity, "medium")
        emo = norm_list(analysis.get("emotion", []), emotions)
        comp = analysis.get("competitor_mentioned", [])
        comp = [safe_str(c).strip() for c in comp if isinstance(c, str)]
        rcs = safe_str(analysis.get("root_cause_summary",""))[:200]
        fix = norm_scalar(analysis.get("suggested_fix_category",""), fix_cats, "unknown")

        # Write normalized JSONL
        norm_obj = {
            "review_id": review_id,
            "metadata": {
                "user": safe_str(metadata.get("user","")),
                "rating": int(metadata.get("rating",0)) if str(metadata.get("rating","")).isdigit() else None,
                "date": safe_str(metadata.get("date","")),
                "month": safe_str(metadata.get("month","")),
                "app_version": safe_str(metadata.get("app_version","")),
                "platform": "android",
                "device_info": safe_str(metadata.get("device_info",""))
            },
            "review_text": review_text,
            "analysis": {
                "is_about_target_product": is_target,
                "review_type": rt,
                "sentiment_type": sent,
                "themes": th,
                "feature_areas": fa,
                "actionability": act,
                "severity": sev,
                "emotion": emo,
                "competitor_mentioned": comp,
                "root_cause_summary": rcs,
                "suggested_fix_category": fix
            }
        }

        f_out.write(json.dumps(norm_obj, ensure_ascii=False) + "\n")

        # Flat row for CSV
        rows.append({
            "review_id": review_id,
            "user": norm_obj["metadata"]["user"],
            "rating": norm_obj["metadata"]["rating"],
            "date": norm_obj["metadata"]["date"],
            "month": norm_obj["metadata"]["month"],
            "app_version": norm_obj["metadata"]["app_version"],
            "platform": norm_obj["metadata"]["platform"],
            "device_info": norm_obj["metadata"]["device_info"],
            "review_text": review_text,
            "is_about_target_product": is_target,
            "review_type": rt,
            "sentiment_type": sent,
            "themes": "|".join(th),
            "feature_areas": "|".join(fa),
            "actionability": act,
            "severity": sev,
            "emotion": "|".join(emo),
            "competitor_mentioned": "|".join(comp),
            "root_cause_summary": rcs,
            "suggested_fix_category": fix
        })

# Save flat CSV
pd.DataFrame(rows).to_csv(ENRICHED_CSV, index=False, encoding="utf-8-sig")

print(f"✅ Enriched JSONL: {ENRICHED_JSONL}")
print(f"✅ Enriched CSV:   {ENRICHED_CSV}")
