from __future__ import annotations

from typing import Any

import pandas as pd

from founder_hiring_pipeline.utils import as_number, clamp, lower_text, map_score, normalize_text, parse_compensation_band_max, weighted_average


SIGNAL = {"strong": 90, "high": 90, "medium": 60, "mixed": 45, "weak": 25, "low": 25, "unknown": 40, "none": 20}
EXPERIENCE = {"direct": 95, "adjacent": 70, "some": 55, "limited": 35, "none": 15}
PROOF = {"public proof": 95, "strong": 85, "some": 60, "limited": 35, "none": 15}
STARTUP = {"founding team": 95, "early-stage": 90, "startup": 80, "scaleup": 65, "agency": 55, "corporate": 35, "none": 25}
REFERENCE = {"strong": 90, "positive": 75, "unknown": 45, "mixed": 35, "weak": 15}
LOCATION = {"strong": 90, "remote ok": 80, "hybrid ok": 70, "needs relocation": 35, "poor": 20}


def compensation_fit(expectation: object, band: object) -> float:
    max_band = parse_compensation_band_max(band)
    expected = as_number(expectation)
    if max_band <= 0 or expected <= 0:
        return 55
    if expected <= max_band:
        return 90
    if expected <= max_band * 1.15:
        return 60
    if expected <= max_band * 1.30:
        return 35
    return 15


def notice_period_fit(days: object) -> float:
    value = as_number(days)
    if value <= 15:
        return 90
    if value <= 30:
        return 75
    if value <= 60:
        return 45
    return 20


def risk_score(row: pd.Series, role: pd.Series) -> float:
    score = 10.0
    risk_text = lower_text(row.get("risk_flags"))
    if "none" in risk_text or not risk_text:
        score += 0
    if "above budget" in risk_text:
        score += 25
    if "long notice" in risk_text:
        score += 20
    if "startup-fit" in risk_text or "ambiguity" in risk_text:
        score += 30
    if "communication" in risk_text:
        score += 20
    if "low ownership" in risk_text:
        score += 30
    if compensation_fit(row.get("compensation_expectation"), role.get("compensation_band")) < 45:
        score += 20
    if notice_period_fit(row.get("notice_period_days")) < 45:
        score += 15
    if map_score(row.get("ambiguity_signal"), SIGNAL) < 45:
        score += 20
    if map_score(row.get("ownership_signal"), SIGNAL) < 45:
        score += 20
    return clamp(score)


def score_candidate_components(row: pd.Series, role: pd.Series) -> dict[str, float]:
    trial_score = as_number(row.get("trial_project_score"), 0)
    return {
        "relevant_experience": map_score(row.get("relevant_experience"), EXPERIENCE, 45),
        "proof_of_work": map_score(row.get("proof_of_work"), PROOF, 45),
        "startup_experience": map_score(row.get("startup_experience"), STARTUP, 45),
        "ownership_signal": map_score(row.get("ownership_signal"), SIGNAL, 45),
        "ambiguity_signal": map_score(row.get("ambiguity_signal"), SIGNAL, 45),
        "execution_signal": map_score(row.get("execution_signal"), SIGNAL, 45),
        "analytical_signal": map_score(row.get("analytical_signal"), SIGNAL, 45),
        "communication_signal": map_score(row.get("communication_signal"), SIGNAL, 45),
        "domain_fit": map_score(row.get("domain_fit"), SIGNAL, 45),
        "tool_fit": map_score(row.get("tool_fit"), SIGNAL, 45),
        "compensation_fit": compensation_fit(row.get("compensation_expectation"), role.get("compensation_band")),
        "notice_period_fit": notice_period_fit(row.get("notice_period_days")),
        "location_fit": map_score(row.get("location_fit"), LOCATION, 55),
        "trial_project_score": trial_score if trial_score > 0 else 45,
        "reference_signal": map_score(row.get("reference_signal"), REFERENCE, 45),
        "risk_flags": 100 - risk_score(row, role),
    }


def startup_fit_score(row: pd.Series) -> float:
    scores = [
        map_score(row.get("startup_experience"), STARTUP, 45),
        map_score(row.get("ownership_signal"), SIGNAL, 45),
        map_score(row.get("ambiguity_signal"), SIGNAL, 45),
        map_score(row.get("execution_signal"), SIGNAL, 45),
    ]
    return round(sum(scores) / len(scores), 1)


def role_fit_score(row: pd.Series) -> float:
    scores = [
        map_score(row.get("relevant_experience"), EXPERIENCE, 45),
        map_score(row.get("domain_fit"), SIGNAL, 45),
        map_score(row.get("tool_fit"), SIGNAL, 45),
        map_score(row.get("proof_of_work"), PROOF, 45),
    ]
    return round(sum(scores) / len(scores), 1)


def execution_score(row: pd.Series) -> float:
    scores = [
        map_score(row.get("execution_signal"), SIGNAL, 45),
        map_score(row.get("analytical_signal"), SIGNAL, 45),
        map_score(row.get("communication_signal"), SIGNAL, 45),
    ]
    return round(sum(scores) / len(scores), 1)


def offer_readiness(candidate_fit: float, risk: float, row: pd.Series, role: pd.Series) -> float:
    trial = as_number(row.get("trial_project_score"), 0)
    reference = map_score(row.get("reference_signal"), REFERENCE, 45)
    comp = compensation_fit(row.get("compensation_expectation"), role.get("compensation_band"))
    readiness = (candidate_fit * 0.45) + ((100 - risk) * 0.20) + (reference * 0.20) + (comp * 0.15)
    if trial > 0:
        readiness = readiness * 0.85 + trial * 0.15
    return round(clamp(readiness), 1)


def candidate_decision(row: pd.Series) -> str:
    fit = as_number(row.get("candidate_fit_score"))
    startup = as_number(row.get("startup_fit_score"))
    risk = as_number(row.get("risk_score"))
    offer = as_number(row.get("offer_readiness_score"))
    trial = as_number(row.get("trial_project_score"))
    if risk >= 80 and fit >= 55:
        return "Founder review needed"
    if risk >= 75 and fit < 55:
        return "Reject"
    if fit >= 82 and startup >= 70 and offer >= 70 and risk < 55:
        return "Strong advance"
    if fit >= 70 and (trial == 0 or startup < 65 or map_score(row.get("domain_fit"), SIGNAL, 45) < 55):
        return "Trial project first"
    if fit >= 68:
        return "Advance with targeted check"
    if fit >= 55:
        return "Hold warm"
    return "Reject"


def next_action(row: pd.Series) -> str:
    decision = normalize_text(row.get("recommended_decision"))
    if decision == "Strong advance":
        return "Move to final founder interview and structured reference check."
    if decision == "Advance with targeted check":
        return "Advance and test the weakest signal in the next interview."
    if decision == "Trial project first":
        return "Assign a narrow trial project with a 3 to 5 day deadline."
    if decision == "Founder review needed":
        return "Founder should review risks before any advance or offer decision."
    if decision == "Hold warm":
        return "Keep warm for later stage or better-matched role."
    return "Reject with clear reason and update tracker."


def score_interpretation(row: pd.Series) -> str:
    return (
        f"Candidate fit {as_number(row.get('candidate_fit_score')):.1f}, "
        f"startup fit {as_number(row.get('startup_fit_score')):.1f}, "
        f"role fit {as_number(row.get('role_fit_score')):.1f}, "
        f"risk {as_number(row.get('risk_score')):.1f}, "
        f"offer readiness {as_number(row.get('offer_readiness_score')):.1f}. "
        f"Recommendation: {normalize_text(row.get('recommended_decision'))}."
    )


def score_candidates(candidates: pd.DataFrame, scored_roles: pd.DataFrame, scoring_config: dict[str, Any]) -> pd.DataFrame:
    roles = scored_roles.set_index("role_id")
    weights = scoring_config.get("weights", {})
    candidate_weights = {key: weights[key] for key in [
        "relevant_experience",
        "proof_of_work",
        "startup_experience",
        "ownership_signal",
        "ambiguity_signal",
        "execution_signal",
        "analytical_signal",
        "communication_signal",
        "domain_fit",
        "tool_fit",
        "compensation_fit",
        "notice_period_fit",
        "location_fit",
        "trial_project_score",
        "reference_signal",
        "risk_flags",
    ]}
    scored = candidates.copy()
    rows: list[dict[str, object]] = []
    for _, candidate in scored.iterrows():
        role = roles.loc[candidate["role_id"]]
        components = score_candidate_components(candidate, role)
        fit = weighted_average(components, candidate_weights)
        startup = startup_fit_score(candidate)
        role_fit = role_fit_score(candidate)
        execution = execution_score(candidate)
        risk = risk_score(candidate, role)
        offer = offer_readiness(fit, risk, candidate, role)
        rows.append({
            "role_title": role["role_title"],
            "candidate_fit_score": fit,
            "startup_fit_score": startup,
            "role_fit_score": role_fit,
            "execution_score": execution,
            "risk_score": risk,
            "offer_readiness_score": offer,
        })
    scored = pd.concat([scored.reset_index(drop=True), pd.DataFrame(rows)], axis=1)
    scored["recommended_decision"] = scored.apply(candidate_decision, axis=1)
    scored["recommended_next_action"] = scored.apply(next_action, axis=1)
    scored["score_interpretation"] = scored.apply(score_interpretation, axis=1)
    return scored


def candidate_scorecard(scored_candidates: pd.DataFrame) -> pd.DataFrame:
    columns = [
        "candidate_id",
        "candidate_name",
        "role_id",
        "role_title",
        "current_stage",
        "candidate_fit_score",
        "startup_fit_score",
        "role_fit_score",
        "execution_score",
        "risk_score",
        "offer_readiness_score",
        "recommended_decision",
        "recommended_next_action",
    ]
    return scored_candidates[columns].sort_values(["candidate_fit_score", "offer_readiness_score"], ascending=[False, False])
