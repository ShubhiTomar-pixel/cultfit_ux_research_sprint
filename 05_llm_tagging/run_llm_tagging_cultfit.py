import csv
import json
from openai import OpenAI
from datetime import datetime

# Initialize client (LM Studio or API)
client = OpenAI(base_url="http://localhost:1234/v1", api_key="lm-studio")

# Build system + user messages
def build_messages(review):
    system_prompt = """SYSTEM:
You are a senior UX/product research analyst. You analyze app reviews for the Indian health & fitness platform Cult.fit (Curefit). The app covers:
- Gyms & group classes (slot booking, center selection, check-in via QR).
- Home workouts (video sessions, structured programs, reminders, streaks).
- Sports facilities via Playpass (badminton, football, etc., slot booking).
- Memberships (Cult Pass tiers), payments (UPI, cards), refunds.
- Cultsport e-commerce (orders, delivery, returns, exchanges).
- Trainers/coaches quality and staff experience at centers.
- Notifications, habit formation, and motivation features.

Important:
- ONLY tag praise/complaints about Cult.fit. If a competitor is praised/criticized, set "is_about_target_product": false and list competitors in "competitor_mentioned".
- Output STRICT JSON per the schema—no extra text.
- Use the controlled vocabularies provided; if none fit, use "other".
- Do NOT invent metadata; retain exactly what is provided.
- Keep "root_cause_summary" concise (<= 20 words).
"""

    user_prompt = f"""USER:
Return JSON only in this schema:

{{
  "review_id": "{review['review_id']}",
  "metadata": {{
    "user": "{review['user']}",
    "rating": {review['rating']},
    "date": "{review['date']}",
    "month": "{review['month']}",
    "app_version": "{review['app_version']}",
    "platform": "android",
    "device_info": "{review['device_info']}"
  }},
  "review_text": "{review['review_text']}",
  "analysis": {{
    "is_about_target_product": true | false,
    "review_type": "complaint | praise | suggestion | question | report | mixed",
    "sentiment_type": "strong_negative | negative | neutral | positive | strong_positive",
    "themes": ["..."],
    "feature_areas": ["..."],
    "actionability": "bug | usability_issue | feature_request | content_feedback | service_issue | policy_pricing | praise | other",
    "severity": "blocker | high | medium | low",
    "emotion": ["..."],
    "competitor_mentioned": ["..."],
    "root_cause_summary": "<<= 20 words, plain English>",
    "suggested_fix_category": "engineering_android | engineering_ios | engineering_backend | app_performance | design_ux | design_ui | copy_content | product_policy_pricing | ops_support | ops_logistics | training_coaches | data_infrastructure | unknown"
  }}
}}

Use ONLY these vocabularies:
- themes: [performance, stability_crash, bug_glitch, onboarding_login, booking_scheduling, payments_refunds, membership_subscription, pricing_value, notifications_reminders, content_quality, personalization, discoverability_navigation, ui_ux, accessibility, device_compatibility, location_gps, customer_support, logistics_fulfillment, checkin_access_qr, play_sports_facilities, trainers_staff_experience, habit_motivation, data_privacy, ads_promotions, other]

- feature_areas: [login_auth, otp_verification, center_discovery, class_booking, slot_availability, waitlist, qr_checkin, home_workouts_video, workout_programs, streaks_gamification, reminders, payments_upi, payments_cards, refunds, cultpass_membership, playpass_sports, coaching_trainers, cultsport_orders_returns, order_tracking, profile_kys, notifications, search, filters_sort, app_update, other]

- sentiment_type: [strong_negative, negative, neutral, positive, strong_positive]
- review_type: [complaint, praise, suggestion, question, report, mixed]
- actionability: [bug, usability_issue, feature_request, content_feedback, service_issue, policy_pricing, praise, other]
- severity: [blocker, high, medium, low]
- emotion: [frustration, anger, disappointment, confusion, annoyance, anxiety, distrust, sadness, surprise_positive, delight, satisfaction, motivation, gratitude, indifference]
- suggested_fix_category: [engineering_android, engineering_ios, engineering_backend, app_performance, design_ux, design_ui, copy_content, product_policy_pricing, ops_support, ops_logistics, training_coaches, data_infrastructure, unknown]
"""

    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ]


# Read reviews CSV
with open("00_data/cleaned/cultfit_reviews_cleaned.csv", "r", encoding="utf-8") as infile:
    reader = csv.DictReader(infile)
    reviews = [row for row in reader]

results = []
for idx, review in enumerate(reviews, 1):
    review["review_id"] = str(idx)  # auto-generate unique review_id

    # Extract month from date
    try:
        if review.get("date"):
            review["month"] = datetime.strptime(review["date"], "%Y-%m-%d").strftime("%B")
        else:
            review["month"] = "unknown"
    except Exception:
        review["month"] = "unknown"

    try:
        response = client.chat.completions.create(
            model="nous-hermes-2-mistral-7b-dpo.Q4_K_S",  # adjust to your LM Studio model name
            messages=build_messages(review),
            temperature=0
        )
        output_text = response.choices[0].message.content.strip()
        parsed = json.loads(output_text)
        results.append(parsed)

        if idx % 25 == 0:
            print(f"Processed {idx}/{len(reviews)} reviews...")

    except Exception as e:
        print(f"⚠️ Error at review {idx}: {e}")
        continue

# Save results
with open("cultfit_tagged_reviews.json", "w", encoding="utf-8") as outfile:
    json.dump(results, outfile, indent=2, ensure_ascii=False)

print("✅ Processing complete. Saved to cultfit_tagged_reviews.json")
