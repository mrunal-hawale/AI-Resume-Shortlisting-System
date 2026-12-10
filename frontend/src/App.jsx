
<<<<<<< HEAD
import Login from "./pages/Login";

function App() {
  return <Login />;
=======

import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";

import Login from "./pages/Login.jsx";
import AdminDashboard from "./pages/Admin/AdminDashboard.jsx";
import CandidateDashboard from "./pages/Candidate/CandidateDashboard.jsx";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Navigate to="/login" replace />} />
        <Route path="/login" element={<Login />} />
        <Route path="/admin" element={<AdminDashboard />} />
        <Route path="/candidate" element={<CandidateDashboard />} />
      </Routes>
    </BrowserRouter>
  );
>>>>>>> 8f72f8f263b3acbd6048300b604a96e39ba4d7ce
}

export default App;
