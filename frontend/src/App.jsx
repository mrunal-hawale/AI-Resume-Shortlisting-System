import { useState } from "react";
import { uploadResume } from "./api";

function CandidateUploadForm() {
  const [candidateName, setCandidateName] = useState("");
  const [file, setFile] = useState(null);
  const [statusMessage, setStatusMessage] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!file) {
      setStatusMessage("Please select a .pdf or .docx file.");
      return;
    }

    try {
      setStatusMessage("Uploading...");
      const result = await uploadResume(candidateName, file);
      setStatusMessage(`${result.message} (ID: ${result.resume_id}, Size: ${result.file_size_kb} KB)`);
    } catch (error) {
      setStatusMessage(`Error: ${error.message}`);
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <input
        type="text"
        placeholder="Candidate Name"
        value={candidateName}
        onChange={(e) => setCandidateName(e.target.value)}
        required
      />
      <input
        type="file"
        accept=".pdf,.docx"
        onChange={(e) => setFile(e.target.files[0])}
        required
      />
      <button type="submit">Upload Resume</button>
      {statusMessage && <p>{statusMessage}</p>}
    </form>
  );
}

export default CandidateUploadForm;
