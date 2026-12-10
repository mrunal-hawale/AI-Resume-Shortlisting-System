<<<<<<< HEAD

import { useState } from "react";

function Login() {
  const [role, setRole] = useState("candidate");

  const handleSubmit = (e) => {
    e.preventDefault();
    alert(`Login as ${role}`);
  };

  return (
    <div className="login-container">
      <div className="login-card">
        <h1>Welcome Back!</h1>
        <p>AI-Based Resume Shortlisting System</p>

        <form onSubmit={handleSubmit}>
          <label>Email Address</label>
          <input
            type="email"
            placeholder="Enter your email"
            required
          />

          <label>Password</label>
          <input
            type="password"
            placeholder="Enter your password"
            required
          />

          <label>Select Role</label>
          <select
            value={role}
            onChange={(e) => setRole(e.target.value)}
          >
            <option value="candidate">Candidate</option>
            <option value="admin">Admin / Recruiter</option>
          </select>

          <button type="submit">Login</button>
        </form>

        <p>Don't have an account? Register here.</p>
      </div>
    </div>
  );
}

export default Login;
=======

import { useState } from "react";

function Login() {
  const [role, setRole] = useState("candidate");

  const handleSubmit = (e) => {
    e.preventDefault();
    alert(`Login as ${role}`);
  };

  return (
    <div className="login-container">
      <div className="login-card">
        <h1>Welcome Back!</h1>
        <p>AI-Based Resume Shortlisting System</p>

        <form onSubmit={handleSubmit}>
          <label>Email Address</label>
          <input
            type="email"
            placeholder="Enter your email"
            required
          />

          <label>Password</label>
          <input
            type="password"
            placeholder="Enter your password"
            required
          />

          <label>Select Role</label>
          <select
            value={role}
            onChange={(e) => setRole(e.target.value)}
          >
            <option value="candidate">Candidate</option>
            <option value="admin">Admin / Recruiter</option>
          </select>

          <button type="submit">Login</button>
        </form>

        <p>Don't have an account? Register here.</p>
      </div>
    </div>
  );
}

export default Login;
>>>>>>> origin/main
