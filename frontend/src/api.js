const API_BASE_URL = "http://127.0.0.1:8000";

// Used by CandidateDashboard.jsx -> POST /user/upload-resume
export async function uploadResume(candidateName, file) {
  const formData = new FormData();
  formData.append("candidate_name", candidateName);
  formData.append("file", file);

  const response = await fetch(`${API_BASE_URL}/user/upload-resume`, {
    method: "POST",
    body: formData,
  });

  const data = await response.json();
  if (!response.ok) {
    throw new Error(data.detail || "Resume upload failed.");
  }
  return data;
}

// Used by AdminDashboard.jsx -> match path & payload to admin_routes.py / job_schema.py
export async function shortlistCandidates(jobPayload) {
  const response = await fetch(`${API_BASE_URL}/admin/shortlist`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(jobPayload),
  });

  const data = await response.json();
  if (!response.ok) {
    throw new Error(data.detail || "Shortlisting request failed.");
  }
  return data;
}
