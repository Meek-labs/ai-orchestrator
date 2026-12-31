"""Offline routing-plan example; no inference, credentials, API or network."""
import argparse
import json

TIERS = {
    "simple": ("minimal", 0, 0),
    "moderate": ("standard", 1, 2),
    "enterprise": ("elevated", 1, 2),
    "advanced": ("elevated", 3, 4),
    "exceptional": ("maximum", 3, 4),
}
CLOUD_CLASSES = {"public_or_synthetic", "sanitized"}
CLASSES = CLOUD_CLASSES | {"internal", "confidential", "regulated", "secret", "unknown"}


def plan(tier, classification, material_benefit=False, allow_cloud=False,
         allow_local=False, user_requested=False, direct_only=False):
    """All classifications are operator/host judgments, not automatic DLP."""
    if tier not in TIERS or classification not in CLASSES:
        raise ValueError("Choose a supported tier and classification.")
    effort, low, high = TIERS[tier]
    if direct_only:
        return {"effort": effort, "supplemental": [0, 0], "eligible": [],
                "reason": "Direct-only mode; tools not invoked."}
    if user_requested:
        low, high = max(low, 1), max(high, 1)
    elif not material_benefit:
        low = high = 0
    eligible = []
    if classification in CLOUD_CLASSES:
        if allow_local:
            eligible.append("approved_local")
        if allow_cloud:
            eligible.append("approved_cloud")
    elif classification not in {"secret", "unknown"} and allow_local:
        eligible.append("approved_local_with_authorized_data_handling")
    if not eligible:
        low = high = 0
    return {"effort": effort, "supplemental": [low, high], "eligible": eligible,
            "reason": "Plan only; verify capabilities, privacy and availability before calling."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tier", choices=TIERS, required=True)
    parser.add_argument("--classification", choices=sorted(CLASSES), required=True)
    parser.add_argument("--material-benefit", action="store_true")
    parser.add_argument("--allow-cloud", action="store_true")
    parser.add_argument("--allow-local", action="store_true")
    parser.add_argument("--user-requested", action="store_true")
    parser.add_argument("--direct-only", action="store_true")
    print(json.dumps(plan(**vars(parser.parse_args())), indent=2))
