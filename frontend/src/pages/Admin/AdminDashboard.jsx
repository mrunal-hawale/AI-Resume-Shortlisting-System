

import { useState } from "react";
import "./AdminDashboard.css";

function AdminDashboard() {

  const [activePage, setActivePage] = useState("Dashboard");
  const [search, setSearch] = useState("");
  const [filter, setFilter] = useState("All");

  const [candidates, setCandidates] = useState([
    {
      id: 1,
      name: "Rahul Sharma",
      email: "rahul@gmail.com",
      skills: "Python, Machine Learning",
      score: 92,
      status: "Shortlisted"
    },
    {
      id: 2,
      name: "Priya Patil",
      email: "priya@gmail.com",
      skills: "Java, React",
      score: 85,
      status: "Pending"
    },
    {
      id: 3,
      name: "Amit Verma",
      email: "amit@gmail.com",
      skills: "Python, SQL",
      score: 78,
      status: "Rejected"
    },
    {
      id: 4,
      name: "Sneha Joshi",
      email: "sneha@gmail.com",
      skills: "AI, Deep Learning",
      score: 96,
      status: "Shortlisted"
    },
    {
      id: 5,
      name: "Karan Shah",
      email: "karan@gmail.com",
      skills: "React, Node.js",
      score: 72,
      status: "Pending"
    }
  ]);

  // Dashboard statistics
  const total = candidates.length;

  const shortlisted = candidates.filter(
    c => c.status === "Shortlisted"
  ).length;

  const rejected = candidates.filter(
    c => c.status === "Rejected"
  ).length;

  const pending = candidates.filter(
    c => c.status === "Pending"
  ).length;

  // Search and filter candidates
  const filteredCandidates = candidates.filter(candidate => {

    const matchesSearch =
      candidate.name.toLowerCase().includes(search.toLowerCase()) ||
      candidate.email.toLowerCase().includes(search.toLowerCase()) ||
      candidate.skills.toLowerCase().includes(search.toLowerCase());

    const matchesFilter =
      filter === "All" || candidate.status === filter;

    const matchesPage =
      activePage === "Dashboard" ||
      activePage === "All Candidates" ||
      (activePage === "Shortlisted" && candidate.status === "Shortlisted") ||
      (activePage === "Rejected" && candidate.status === "Rejected");

    return matchesSearch && matchesFilter && matchesPage;
  });

  // Update candidate status
  const updateStatus = (id, newStatus) => {

    setCandidates(previous =>
      previous.map(candidate =>
        candidate.id === id
          ? { ...candidate, status: newStatus }
          : candidate
      )
    );
  };

  // Download CSV report
  const downloadReport = () => {

    const headers = [
      "Name",
      "Email",
      "Skills",
      "Match Score",
      "Status"
    ];

    const rows = candidates.map(candidate => [
      candidate.name,
      candidate.email,
      candidate.skills,
      candidate.score + "%",
      candidate.status
    ]);

    const csvContent = [
      headers,
      ...rows
    ].map(row =>
      row.map(value =>
        `"${String(value).replace(/"/g, '""')}"`
      ).join(",")
    ).join("\n");

    const blob = new Blob([csvContent], {
      type: "text/csv;charset=utf-8;"
    });

    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");

    link.href = url;
    link.download = "candidate_report.csv";
    link.click();

    URL.revokeObjectURL(url);
  };

  return (

    <div className="admin-container">

      {/* Sidebar */}

      <aside className="sidebar">

        <h2>AI Resume</h2>

        <ul>
          {[
            "Dashboard",
            "All Candidates",
            "Shortlisted",
            "Rejected",
            "Reports",
            "Settings"
          ].map(item => (

            <li
              key={item}
              className={activePage === item ? "active" : ""}
              onClick={() => {
                setActivePage(item);
                setSearch("");
                setFilter("All");
              }}
            >
              {item}
            </li>

          ))}
        </ul>

      </aside>


      {/* Main Content */}

      <main className="main-content">

        <header className="dashboard-header">

          <div>
            <h1>{activePage}</h1>
            <p>AI Resume Shortlisting System</p>
          </div>

          <button onClick={downloadReport}>
            Download Report
          </button>

        </header>


        {/* Dashboard Statistics */}

        <div className="stats-container">

          <div className="stat-card">
            <h3>Total Resumes</h3>
            <h2>{total}</h2>
          </div>

          <div className="stat-card">
            <h3>Shortlisted</h3>
            <h2>{shortlisted}</h2>
          </div>

          <div className="stat-card">
            <h3>Rejected</h3>
            <h2>{rejected}</h2>
          </div>

          <div className="stat-card">
            <h3>Pending</h3>
            <h2>{pending}</h2>
          </div>

        </div>


        {/* Reports Page */}

        {activePage === "Reports" && (
          <section className="candidate-section">
            <h2>Candidate Reports</h2>
            <p>Total candidates: {total}</p>
            <p>Shortlisted candidates: {shortlisted}</p>
            <p>Rejected candidates: {rejected}</p>
            <p>Pending applications: {pending}</p>

            <button onClick={downloadReport}>
              Export Candidate CSV
            </button>
          </section>
        )}


        {/* Settings Page */}

        {activePage === "Settings" && (
          <section className="candidate-section">
            <h2>Admin Settings</h2>
            <p>Administrator: System Admin</p>
            <p>Application: AI Resume Shortlisting System</p>
            <p>Version: 1.0</p>
            <p>Data mode: Static demonstration data</p>
          </section>
        )}


        {/* Candidate Management */}

        {activePage !== "Reports" &&
         activePage !== "Settings" && (

          <section className="candidate-section">

            <h2>Candidate Management</h2>

            <div className="filter-container">

              <input
                type="text"
                placeholder="Search by name, email or skills..."
                value={search}
                onChange={e => setSearch(e.target.value)}
              />

              <select
                value={filter}
                onChange={e => setFilter(e.target.value)}
              >
                <option value="All">All Status</option>
                <option value="Shortlisted">Shortlisted</option>
                <option value="Rejected">Rejected</option>
                <option value="Pending">Pending</option>
              </select>

            </div>


            <div className="table-wrapper">

              <table>

                <thead>
                  <tr>
                    <th>Name</th>
                    <th>Email</th>
                    <th>Skills</th>
                    <th>AI Match</th>
                    <th>Status</th>
                    <th>Actions</th>
                  </tr>
                </thead>

                <tbody>

                  {filteredCandidates.map(candidate => (

                    <tr key={candidate.id}>

                      <td>{candidate.name}</td>

                      <td>{candidate.email}</td>

                      <td>{candidate.skills}</td>

                      <td>
                        <strong>{candidate.score}%</strong>
                      </td>

                      <td>
                        <span className={`status ${candidate.status.toLowerCase()}`}>
                          {candidate.status}
                        </span>
                      </td>

                      <td className="action-buttons">

                        {candidate.status !== "Shortlisted" && (
                          <button
                            className="shortlist-btn"
                            onClick={() =>
                              updateStatus(candidate.id, "Shortlisted")
                            }
                          >
                            Shortlist
                          </button>
                        )}

                        {candidate.status !== "Rejected" && (
                          <button
                            className="reject-btn"
                            onClick={() =>
                              updateStatus(candidate.id, "Rejected")
                            }
                          >
                            Reject
                          </button>
                        )}

                      </td>

                    </tr>

                  ))}

                  {filteredCandidates.length === 0 && (
                    <tr>
                      <td colSpan="6">
                        No candidates found.
                      </td>
                    </tr>
                  )}

                </tbody>

              </table>

            </div>

          </section>

        )}

      </main>

    </div>

  );
}

export default AdminDashboard;
