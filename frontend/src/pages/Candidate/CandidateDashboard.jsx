
import React, { useState } from "react";
import "./CandidateDashboard.css";

function CandidateDashboard() {
  const [activeTab, setActiveTab] = useState("Dashboard");
  const [resume, setResume] = useState(null);

  const [profile, setProfile] = useState({
    name: "Rimzim Borkar",
    email: "rimzim@example.com",
    phone: "9876543210",
    education: "MSc Computer Applications",
    skills: "Python, Java, React, Machine Learning, SQL",
    experience: "Fresher",
  });

  const jobs = [
    {
      id: 1,
      title: "Python Developer",
      company: "Tech Solutions",
      location: "Pune",
      type: "Full Time",
      match: 95,
    },
    {
      id: 2,
      title: "AI/ML Engineer",
      company: "Innovate AI",
      location: "Mumbai",
      type: "Full Time",
      match: 90,
    },
    {
      id: 3,
      title: "React Developer",
      company: "Digital Systems",
      location: "Remote",
      type: "Full Time",
      match: 85,
    },
  ];

  const applications = [
    {
      id: 1,
      company: "Tech Solutions",
      role: "Python Developer",
      date: "08 Dec 2026",
      status: "Shortlisted",
    },
    {
      id: 2,
      company: "Innovate AI",
      role: "AI/ML Engineer",
      date: "05 Dec 2026",
      status: "Pending",
    },
    {
      id: 3,
      company: "Digital Systems",
      role: "React Developer",
      date: "02 Dec 2026",
      status: "Rejected",
    },
  ];

  const handleResumeUpload = (event) => {
    const file = event.target.files[0];

    if (!file) return;

    const allowedTypes = [
      "application/pdf",
      "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
      "application/msword",
    ];

    if (!allowedTypes.includes(file.type)) {
      alert("Please upload a PDF or DOC/DOCX resume.");
      event.target.value = "";
      return;
    }

    setResume(file);
  };

  const handleProfileChange = (event) => {
    const { name, value } = event.target;

    setProfile((previous) => ({
      ...previous,
      [name]: value,
    }));
  };

  const renderDashboard = () => (
    <>
      <div className="candidate-welcome">
        <div>
          <h2>Welcome back, {profile.name}!</h2>
          <p>Track your applications and discover career opportunities.</p>
        </div>
        <div className="candidate-avatar">
          {profile.name.charAt(0).toUpperCase()}
        </div>
      </div>

      <div className="candidate-stats">
        <div className="candidate-stat-card">
          <h3>03</h3>
          <p>Total Applications</p>
        </div>

        <div className="candidate-stat-card">
          <h3>01</h3>
          <p>Shortlisted</p>
        </div>

        <div className="candidate-stat-card">
          <h3>01</h3>
          <p>Pending</p>
        </div>

        <div className="candidate-stat-card">
          <h3>90%</h3>
          <p>AI Match Score</p>
        </div>
      </div>

      <div className="candidate-content-grid">
        <div className="candidate-panel">
          <h3>Resume Analysis</h3>
          <div className="candidate-score-circle">
            <span>90%</span>
          </div>
          <p className="candidate-score-text">
            Your sample resume match score
          </p>
          <p className="candidate-muted">
            Actual AI analysis will be available after backend integration.
          </p>
          <button
            className="candidate-primary-btn"
            onClick={() => setActiveTab("Resume")}
          >
            Upload Resume
          </button>
        </div>

        <div className="candidate-panel">
          <h3>Profile Overview</h3>
          <p><strong>Name:</strong> {profile.name}</p>
          <p><strong>Education:</strong> {profile.education}</p>
          <p><strong>Experience:</strong> {profile.experience}</p>
          <p><strong>Skills:</strong> {profile.skills}</p>
          <button
            className="candidate-secondary-btn"
            onClick={() => setActiveTab("Profile")}
          >
            View Profile
          </button>
        </div>
      </div>

      <div className="candidate-panel candidate-job-section">
        <h3>Recommended Jobs</h3>
        {jobs.map((job) => (
          <div className="candidate-job-card" key={job.id}>
            <div>
              <h4>{job.title}</h4>
              <p>{job.company} | {job.location} | {job.type}</p>
            </div>
            <span className="candidate-match">{job.match}% Match</span>
          </div>
        ))}
      </div>
    </>
  );

  const renderProfile = () => (
    <div className="candidate-panel">
      <h2>My Profile</h2>
      <p className="candidate-muted">Manage your personal and professional details.</p>

      <form
        className="candidate-profile-form"
        onSubmit={(event) => {
          event.preventDefault();
          alert("Profile updated successfully!");
        }}
      >
        <label>Full Name</label>
        <input
          name="name"
          value={profile.name}
          onChange={handleProfileChange}
          required
        />

        <label>Email Address</label>
        <input
          name="email"
          type="email"
          value={profile.email}
          onChange={handleProfileChange}
          required
        />

        <label>Phone Number</label>
        <input
          name="phone"
          value={profile.phone}
          onChange={handleProfileChange}
        />

        <label>Education</label>
        <input
          name="education"
          value={profile.education}
          onChange={handleProfileChange}
        />

        <label>Skills</label>
        <textarea
          name="skills"
          value={profile.skills}
          onChange={handleProfileChange}
          rows="3"
        />

        <label>Experience</label>
        <input
          name="experience"
          value={profile.experience}
          onChange={handleProfileChange}
        />

        <button className="candidate-primary-btn" type="submit">
          Save Profile
        </button>
      </form>
    </div>
  );

  const renderResume = () => (
    <div className="candidate-panel">
      <h2>Upload Your Resume</h2>
      <p className="candidate-muted">
        Upload your latest resume in PDF or Word format.
      </p>

      <div className="candidate-upload-box">
        <div className="candidate-upload-icon">📄</div>
        <h3>Select Your Resume</h3>
        <p>Supported formats: PDF, DOC and DOCX</p>

        <input
          type="file"
          accept=".pdf,.doc,.docx"
          onChange={handleResumeUpload}
        />

        {resume && (
          <div className="candidate-file-success">
            <p>Selected: {resume.name}</p>
            <p>File size: {(resume.size / 1024).toFixed(2)} KB</p>
          </div>
        )}
      </div>

      <div className="candidate-analysis-info">
        <h3>AI Resume Analysis</h3>
        <p>
          Once the Python backend is connected, your resume will be
          analyzed for skills, experience, keywords and job suitability.
        </p>
        <p><strong>Current status:</strong> Frontend demo only</p>
      </div>
    </div>
  );

  const renderJobs = () => (
    <div className="candidate-panel">
      <h2>Recommended Jobs</h2>
      <p className="candidate-muted">
        Explore job opportunities based on your profile.
      </p>

      {jobs.map((job) => (
        <div className="candidate-job-card" key={job.id}>
          <div>
            <h3>{job.title}</h3>
            <p>{job.company}</p>
            <p>{job.location} | {job.type}</p>
          </div>
          <div className="candidate-job-actions">
            <span className="candidate-match">{job.match}% Match</span>
            <button
              className="candidate-primary-btn"
              onClick={() => alert("Job application will be enabled after backend integration.")}
            >
              Apply Now
            </button>
          </div>
        </div>
      ))}
    </div>
  );

  const renderApplications = () => (
    <div className="candidate-panel">
      <h2>My Applications</h2>
      <p className="candidate-muted">
        Track the current status of your job applications.
      </p>

      <div className="candidate-table-wrapper">
        <table className="candidate-table">
          <thead>
            <tr>
              <th>Company</th>
              <th>Position</th>
              <th>Applied Date</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody>
            {applications.map((application) => (
              <tr key={application.id}>
                <td>{application.company}</td>
                <td>{application.role}</td>
                <td>{application.date}</td>
                <td>
                  <span
                    className={`candidate-status ${application.status.toLowerCase()}`}
                  >
                    {application.status}
                  </span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );

  const renderContent = () => {
    switch (activeTab) {
      case "Profile":
        return renderProfile();
      case "Resume":
        return renderResume();
      case "Jobs":
        return renderJobs();
      case "Applications":
        return renderApplications();
      default:
        return renderDashboard();
    }
  };

  const menuItems = [
    { name: "Dashboard", icon: "⌂" },
    { name: "Profile", icon: "👤" },
    { name: "Resume", icon: "📄" },
    { name: "Jobs", icon: "💼" },
    { name: "Applications", icon: "📋" },
  ];

  return (
    <div className="candidate-layout">
      <aside className="candidate-sidebar">
        <h2 className="candidate-logo">ResumeAI</h2>
        <p className="candidate-role">CANDIDATE PORTAL</p>

        <nav>
          {menuItems.map((item) => (
            <button
              key={item.name}
              className={`candidate-nav-item ${
                activeTab === item.name ? "active" : ""
              }`}
              onClick={() => setActiveTab(item.name)}
            >
              <span>{item.icon}</span>
              {item.name}
            </button>
          ))}
        </nav>

        <button
          className="candidate-logout"
          onClick={() => alert("Login functionality will be added later.")}
        >
          ↪ Logout
        </button>
      </aside>

      <main className="candidate-main">
        <header className="candidate-topbar">
          <h3>{activeTab}</h3>
          <span>Candidate Portal</span>
        </header>

        <section className="candidate-page-content">
          {renderContent()}
        </section>
      </main>
    </div>
  );
}

export default CandidateDashboard;
