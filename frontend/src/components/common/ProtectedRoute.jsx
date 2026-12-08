import { Navigate, Outlet } from 'react-router-dom';
import Spinner from './Spinner';
import { useAuth } from '../../context/AuthContext';

export default function ProtectedRoute({ adminOnly = false }) {
  const { loading, isAuthenticated, user } = useAuth();

  if (loading) return <Spinner label="Checking your session" />;
  if (!isAuthenticated) return <Navigate to="/login" replace />;
  if (adminOnly && !user?.is_admin) return <Navigate to="/dashboard" replace />;
  return <Outlet />;
}
