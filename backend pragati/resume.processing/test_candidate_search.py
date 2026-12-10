import csv
import tempfile
import unittest
from pathlib import Path

from candidate_search import (
    Candidate,
    load_candidates,
    rank_candidates,
    search_candidates,
)


def make_candidate(
    name: str,
    skills: tuple[str, ...],
    experience_years: float,
    job_role: str = "Data Scientist",
    education: str = "B.Sc",
) -> Candidate:
    return Candidate(
        resume_id=name,
        name=name,
        skills=skills,
        experience_years=experience_years,
        education=education,
        certifications=(),
        job_role=job_role,
    )


class CandidateSearchTests(unittest.TestCase):
    def test_search_filters_by_query_and_all_requested_skills(self) -> None:
        candidates = [
            make_candidate("Alex", ("Python", "SQL"), 5),
            make_candidate("Sam", ("Python",), 8),
            make_candidate("Taylor", ("Python", "SQL"), 2, "Analyst"),
        ]

        results = search_candidates(
            candidates,
            query="alex",
            skills=("python", "SQL"),
            minimum_experience=4,
            job_role="data scientist",
        )

        self.assertEqual([candidate.name for candidate in results], ["Alex"])

    def test_ranking_weights_skills_experience_and_role(self) -> None:
        candidates = [
            make_candidate("Best", ("Python", "SQL"), 5),
            make_candidate("Partial", ("Python",), 2, "Analyst"),
        ]

        ranked = rank_candidates(
            candidates,
            required_skills=("python", "sql"),
            required_experience=5,
            job_role="Data Scientist",
        )

        self.assertEqual(ranked[0].candidate.name, "Best")
        self.assertEqual(ranked[0].score, 100.0)
        self.assertEqual(ranked[1].score, 43.0)
        self.assertEqual(ranked[1].matched_skills, ("python",))
        self.assertEqual(ranked[1].missing_skills, ("sql",))

    def test_skill_only_score_is_normalized_and_ties_are_stable(self) -> None:
        candidates = [
            make_candidate("First", ("Python",), 1),
            make_candidate("Second", ("Python",), 10),
        ]

        ranked = rank_candidates(candidates, required_skills=("python", "sql"))

        self.assertEqual([result.candidate.name for result in ranked], ["First", "Second"])
        self.assertEqual([result.score for result in ranked], [50.0, 50.0])

    def test_csv_loader_parses_the_project_columns(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            csv_path = Path(temporary_directory) / "candidates.csv"
            with csv_path.open("w", encoding="utf-8", newline="") as csv_file:
                writer = csv.DictWriter(
                    csv_file,
                    fieldnames=[
                        "Resume_ID",
                        "Name",
                        "Skills",
                        "Experience (Years)",
                        "Education",
                        "Certifications",
                        "Job Role",
                    ],
                )
                writer.writeheader()
                writer.writerow(
                    {
                        "Resume_ID": "1",
                        "Name": "Alex",
                        "Skills": "Python, SQL",
                        "Experience (Years)": "5",
                        "Education": "B.Sc",
                        "Certifications": "None",
                        "Job Role": "Data Scientist",
                    }
                )

            candidate = load_candidates(csv_path)[0]

        self.assertEqual(candidate.skills, ("Python", "SQL"))
        self.assertEqual(candidate.certifications, ())
        self.assertEqual(candidate.experience_years, 5.0)

    def test_invalid_experience_is_reported_with_csv_line(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            csv_path = Path(temporary_directory) / "candidates.csv"
            csv_path.write_text(
                "Resume_ID,Name,Skills,Experience (Years),Education,"
                "Certifications,Job Role\n1,Alex,Python,unknown,B.Sc,None,Engineer\n",
                encoding="utf-8",
            )

            with self.assertRaisesRegex(ValueError, "CSV line 2"):
                load_candidates(csv_path)

    def test_invalid_experience_requirements_are_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "greater than zero"):
            rank_candidates([], required_experience=0)
        with self.assertRaisesRegex(ValueError, "cannot be negative"):
            search_candidates([], minimum_experience=-1)


if __name__ == "__main__":
    unittest.main()
