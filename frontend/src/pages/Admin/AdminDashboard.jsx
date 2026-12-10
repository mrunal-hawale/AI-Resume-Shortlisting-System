import { useState } from "react";
import "./AdminDashboard.css";
import { shortlistCandidates } from "../../api";

function AdminDashboard() {
  const [jobRole, setJobRole] = useState("");
  const [skills, setSkills] = useState("");
  const [experienceYears, setExperienceYears] = useState(0);
  const [candidates, setCandidates] = useState([]);
  const [error, setError] = useState("");

  const handleShortlistSubmit = async (e) => {
    e.preventDefault();
    setError("");

    try {
      // Match these keys to your Pydantic fields in job_schema.py
      const payload = {
        job_role: jobRole,
        skills: skills,
        experience_years: Number(experienceYears),
      };

      const data = await shortlistCandidates(payload);
      setCandidates(Array.isArray(data) ? data : data.shortlisted_candidates || []);
    } catch (err) {
      setError(err.message);
    }
  };

  return (
    <div className="admin-dashboard">
      {/* Keep your existing .sidebar and .main-content JSX and bind your form/table */}
      <form onSubmit={handleShortlistSubmit}>
        <input
          type="text"
          placeholder="Job Role (e.g. Python Developer)"
          value={jobRole}
          onChange={(e) => setJobRole(e.target.value)}
          required
        />
        <input
          type="text"
          placeholder="Required Skills (e.g. Python, FastAPI, SQL)"
          value={skills}
          onChange={(e) => setSkills(e.target.value)}
          required
        />
        <input
          type="number"
          placeholder="Min Experience (Years)"
          value={experienceYears}
          onChange={(e) => setExperienceYears(e.target.value)}
        />
        <button type="submit">Shortlist Candidates</button>
      </form>

      {error && <p className="error-text">{error}</p>}

      <ul>
        {candidates.map((item, idx) => (
          <li key={item.resume_id || idx}>
            {item.name || item.candidate_name} — {item.job_role || item.skills}
          </li>
        ))}
      </ul>
    </div>
  );
}

export default AdminDashboard;
