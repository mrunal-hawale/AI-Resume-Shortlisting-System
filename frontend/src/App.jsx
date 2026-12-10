
<<<<<<< HEAD
<<<<<<< HEAD
=======
>>>>>>> d54dd5c1da6d565ac930ba8a9b3419fabb00f6da
import Login from "./pages/Login";

function App() {
  return <Login />;
<<<<<<< HEAD
=======
=======
}

export default App;

>>>>>>> d54dd5c1da6d565ac930ba8a9b3419fabb00f6da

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
<<<<<<< HEAD
>>>>>>> 8f72f8f263b3acbd6048300b604a96e39ba4d7ce
=======
>>>>>>> d54dd5c1da6d565ac930ba8a9b3419fabb00f6da
}

export default App;
