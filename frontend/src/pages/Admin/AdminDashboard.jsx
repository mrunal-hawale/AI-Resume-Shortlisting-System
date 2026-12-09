
import "./AdminDashboard.css";

function AdminDashboard() {
  return (
    <div className="admin-container">

      <aside className="sidebar">
        <h2>AI Resume</h2>
        <ul>
          <li>Dashboard</li>
          <li>All Candidates</li>
          <li>Shortlisted</li>
          <li>Rejected</li>
          <li>Settings</li>
        </ul>
      </aside>

      <main className="main-content">
        <header className="dashboard-header">
          <div>
            <h1>Admin Dashboard</h1>
            <p>Manage and analyze candidate resumes</p>
          </div>
          <button>View Reports</button>
        </header>

        <div className="stats-container">
          <div className="stat-card">
            <h3>Total Resumes</h3>
            <h2>250</h2>
          </div>

          <div className="stat-card">
            <h3>Shortlisted</h3>
            <h2>120</h2>
          </div>

          <div className="stat-card">
            <h3>Rejected</h3>
            <h2>80</h2>
          </div>

          <div className="stat-card">
            <h3>Pending</h3>
            <h2>50</h2>
          </div>
        </div>

        <section className="candidate-section">
          <h2>Recent Candidates</h2>
          <table>
            <thead>
              <tr>
                <th>Name</th>
                <th>Skills</th>
                <th>Match Score</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td>Rahul Sharma</td>
                <td>Python, Machine Learning</td>
                <td>92%</td>
                <td>Shortlisted</td>
              </tr>
              <tr>
                <td>Priya Patil</td>
                <td>Java, React</td>
                <td>85%</td>
                <td>Pending</td>
              </tr>
            </tbody>
          </table>
        </section>
      </main>

    </div>
  );
}

export default AdminDashboard;
