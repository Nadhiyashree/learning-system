import { lazy, Suspense } from 'react';
import { Navigate, Route, Routes } from 'react-router-dom';
import { useLearning } from './context/LearningContext.jsx';

const AppShell = lazy(() => import('./components/AppShell.jsx'));
const Login = lazy(() => import('./pages/Login.jsx'));
const Register = lazy(() => import('./pages/Register.jsx'));
const Dashboard = lazy(() => import('./pages/Dashboard.jsx'));
const LearnerProfile = lazy(() => import('./pages/LearnerProfile.jsx'));
const SkillGapAnalysis = lazy(() => import('./pages/SkillGapAnalysis.jsx'));
const CourseRecommendations = lazy(() => import('./pages/CourseRecommendations.jsx'));
const LearningProgress = lazy(() => import('./pages/LearningProgress.jsx'));
const FinalReport = lazy(() => import('./pages/FinalReport.jsx'));

function ProtectedRoute({ children }) {
  const { user } = useLearning();
  return user ? children : <Navigate to="/login" replace />;
}

function GuestRoute({ children }) {
  const { user } = useLearning();
  return user ? <Navigate to="/dashboard" replace /> : children;
}

export default function App() {
  return (
    <Suspense fallback={<div className="route-loading" role="status">Loading your learning space…</div>}>
      <Routes>
        <Route path="/login" element={<GuestRoute><Login /></GuestRoute>} />
        <Route path="/register" element={<GuestRoute><Register /></GuestRoute>} />
        <Route path="/" element={<Navigate to="/dashboard" replace />} />
        <Route element={<ProtectedRoute><AppShell /></ProtectedRoute>}>
          <Route path="/dashboard" element={<Dashboard />} />
          <Route path="/profile" element={<LearnerProfile />} />
          <Route path="/skill-gap" element={<SkillGapAnalysis />} />
          <Route path="/courses" element={<CourseRecommendations />} />
          <Route path="/progress" element={<LearningProgress />} />
          <Route path="/report" element={<FinalReport />} />
        </Route>
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </Suspense>
  );
}
