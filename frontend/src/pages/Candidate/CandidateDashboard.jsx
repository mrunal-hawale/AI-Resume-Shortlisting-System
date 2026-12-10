import { useState } from "react";
import "./CandidateDashboard.css";
import { uploadResume } from "../../api";

function CandidateDashboard() {
  const [candidateName, setCandidateName] = useState("");
  const [selectedFile, setSelectedFile] = useState(null);
  const [statusMessage, setStatusMessage] = useState("");
  const [isUploading, setIsUploading] = useState(false);

  const handleUploadSubmit = async (e) => {
    e.preventDefault();
    if (!selectedFile) {
      setStatusMessage("Please select a .pdf or .docx file.");
      return;
    }

    try {
      setIsUploading(true);
      setStatusMessage("Uploading resume...");
      const result = await uploadResume(candidateName, selectedFile);
      setStatusMessage(
        `${result.message} (ID: ${result.resume_id}, Size: ${result.file_size_kb} KB)`
      );
    } catch (error) {
      setStatusMessage(`Error: ${error.message}`);
    } finally {
      setIsUploading(false);
    }
  };

  return (
    <div className="candidate-dashboard">
      {/* Keep your existing JSX structure and bind your inputs/button to the handlers below */}
      <form onSubmit={handleUploadSubmit}>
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
          onChange={(e) => setSelectedFile(e.target.files[0])}
          required
        />
        <button type="submit" disabled={isUploading}>
          {isUploading ? "Uploading..." : "Upload Resume"}
        </button>
      </form>
      {statusMessage && <p>{statusMessage}</p>}
    </div>
  );
}

export default CandidateDashboard;
