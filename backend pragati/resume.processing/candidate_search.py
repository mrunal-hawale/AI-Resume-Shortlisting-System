import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Sequence


_RANKING_WEIGHTS = {
    "skills": 70,
    "experience": 20,
    "job_role": 10,
}


@dataclass(frozen=True)
class Candidate:
    resume_id: str
    name: str
    skills: tuple[str, ...]
    experience_years: float
    education: str
    certifications: tuple[str, ...]
    job_role: str


@dataclass(frozen=True)
class RankedCandidate:
    candidate: Candidate
    score: float
    matched_skills: tuple[str, ...]
    missing_skills: tuple[str, ...]


def _split_values(value: str) -> tuple[str, ...]:
    if not value.strip() or value.strip().casefold() == "none":
        return ()
    return tuple(part.strip() for part in value.split(",") if part.strip())


def load_candidates(csv_path: str | Path) -> list[Candidate]:
    """Load candidate fields from the project's resume screening CSV."""
    required_columns = {
        "Resume_ID",
        "Name",
        "Skills",
        "Experience (Years)",
        "Education",
        "Certifications",
        "Job Role",
    }

    with Path(csv_path).open(encoding="utf-8-sig", newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        columns = set(reader.fieldnames or ())
        missing_columns = required_columns - columns
        if missing_columns:
            raise ValueError(
                "Candidate CSV is missing required columns: "
                + ", ".join(sorted(missing_columns))
            )

        candidates = []
        for line_number, row in enumerate(reader, start=2):
            try:
                experience_years = float(row["Experience (Years)"])
            except (TypeError, ValueError) as error:
                raise ValueError(
                    f"Invalid experience value on CSV line {line_number}"
                ) from error

            candidates.append(
                Candidate(
                    resume_id=row["Resume_ID"].strip(),
                    name=row["Name"].strip(),
                    skills=_split_values(row["Skills"]),
                    experience_years=experience_years,
                    education=row["Education"].strip(),
                    certifications=_split_values(row["Certifications"]),
                    job_role=row["Job Role"].strip(),
                )
            )

    return candidates


def search_candidates(
    candidates: Iterable[Candidate],
    *,
    query: str | None = None,
    skills: Sequence[str] = (),
    minimum_experience: float | None = None,
    job_role: str | None = None,
    education: str | None = None,
) -> list[Candidate]:
    """Filter candidates by text, all requested skills, and exact field filters."""
    normalized_query = (query or "").strip().casefold()
    required_skills = {skill.strip().casefold() for skill in skills if skill.strip()}
    normalized_role = (job_role or "").strip().casefold()
    normalized_education = (education or "").strip().casefold()

    if minimum_experience is not None and minimum_experience < 0:
        raise ValueError("minimum_experience cannot be negative")

    results = []
    for candidate in candidates:
        candidate_skills = {skill.casefold() for skill in candidate.skills}
        if not required_skills.issubset(candidate_skills):
            continue
        if (
            minimum_experience is not None
            and candidate.experience_years < minimum_experience
        ):
            continue
        if normalized_role and candidate.job_role.casefold() != normalized_role:
            continue
        if normalized_education and candidate.education.casefold() != normalized_education:
            continue

        searchable_text = " ".join(
            (
                candidate.name,
                candidate.job_role,
                candidate.education,
                *candidate.skills,
                *candidate.certifications,
            )
        ).casefold()
        if normalized_query and normalized_query not in searchable_text:
            continue

        results.append(candidate)

    return results


def rank_candidates(
    candidates: Iterable[Candidate],
    *,
    required_skills: Sequence[str] = (),
    required_experience: float | None = None,
    job_role: str | None = None,
) -> list[RankedCandidate]:
    """Rank candidates by requirement match, returning scores from 0 to 100."""
    skills = tuple(dict.fromkeys(skill.strip() for skill in required_skills if skill.strip()))
    normalized_skills = {skill.casefold() for skill in skills}
    normalized_role = (job_role or "").strip().casefold()

    if required_experience is not None and required_experience <= 0:
        raise ValueError("required_experience must be greater than zero")

    active_weights = {
        key: weight
        for key, weight in _RANKING_WEIGHTS.items()
        if (
            (key == "skills" and normalized_skills)
            or (key == "experience" and required_experience is not None)
            or (key == "job_role" and normalized_role)
        )
    }
    total_weight = sum(active_weights.values())

    ranked = []
    for position, candidate in enumerate(candidates):
        candidate_skills = {skill.casefold() for skill in candidate.skills}
        matched_skills = tuple(
            skill for skill in skills if skill.casefold() in candidate_skills
        )
        missing_skills = tuple(
            skill for skill in skills if skill.casefold() not in candidate_skills
        )

        weighted_score = 0.0
        if "skills" in active_weights:
            weighted_score += (
                active_weights["skills"] * len(matched_skills) / len(skills)
            )
        if "experience" in active_weights:
            experience_match = min(
                candidate.experience_years / required_experience, 1.0
            )
            weighted_score += active_weights["experience"] * experience_match
        if "job_role" in active_weights:
            role_match = candidate.job_role.casefold() == normalized_role
            weighted_score += active_weights["job_role"] * role_match

        score = round(weighted_score / total_weight * 100, 2) if total_weight else 0.0
        ranked.append(
            (
                position,
                RankedCandidate(
                    candidate=candidate,
                    score=score,
                    matched_skills=matched_skills,
                    missing_skills=missing_skills,
                ),
            )
        )

    ranked.sort(key=lambda result: (-result[1].score, result[0]))
    return [result for _, result in ranked]
