import { useState } from "react";
import "./App.css";
import Login from "./pages/Login";
import CandidateDashboard from "./pages/Candidate/CandidateDashboard";
import AdminDashboard from "./pages/Admin/AdminDashboard";

function App() {
  const [role, setRole] = useState("candidate"); // "login" | "candidate" | "admin"

  return (
    <div>
      <header style={{ display: "flex", gap: "10px", padding: "10px 20px", background: "#1e293b", color: "#fff" }}>
        <button onClick={() => setRole("login")}>Login</button>
        <button onClick={() => setRole("candidate")}>Candidate Dashboard</button>
        <button onClick={() => setRole("admin")}>Admin Dashboard</button>
      </header>

      {role === "login" && <Login onSelectRole={setRole} />}
      {role === "candidate" && <CandidateDashboard />}
      {role === "admin" && <AdminDashboard />}
    </div>
  );
}

export default App;
