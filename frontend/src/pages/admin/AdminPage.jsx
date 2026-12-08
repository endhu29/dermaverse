import { useEffect, useState } from 'react';
import { Activity, BarChart3, Shield, Users } from 'lucide-react';
import Card, { CardTitle } from '../../components/common/Card';
import Spinner from '../../components/common/Spinner';
import Alert from '../../components/common/Alert';
import Badge from '../../components/common/Badge';
import { getAdminStats, getAdminUsers, getAdminAnalyses, getAdminRecommendations } from '../../services/adminService';
import { getErrorMessage } from '../../services/api/client';

function StatCard({ icon: Icon, label, value }) {
  return (
    <Card className="flex items-center justify-between">
      <div>
        <p className="text-xs text-muted">{label}</p>
        <p className="mt-1 text-2xl font-display">{value}</p>
      </div>
      <span className="grid h-11 w-11 place-items-center rounded-2xl bg-sage/25 text-forest">
        <Icon size={19} />
      </span>
    </Card>
  );
}

export default function AdminPage() {
  const [stats, setStats] = useState(null);
  const [users, setUsers] = useState([]);
  const [analyses, setAnalyses] = useState([]);
  const [recommendations, setRecommendations] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    let active = true;
    Promise.all([
      getAdminStats(),
      getAdminUsers({ limit: 10 }),
      getAdminAnalyses({ limit: 10 }),
      getAdminRecommendations({ limit: 10 }),
    ])
      .then(([statsData, usersData, analysesData, recsData]) => {
        if (!active) return;
        setStats(statsData);
        setUsers(usersData.items || []);
        setAnalyses(analysesData.items || []);
        setRecommendations(recsData.items || []);
      })
      .catch((err) => active && setError(getErrorMessage(err)))
      .finally(() => active && setLoading(false));
    return () => {
      active = false;
    };
  }, []);

  if (loading) return <Spinner label="Loading admin overview" />;

  if (error) {
    return (
      <Alert tone="error" title="Admin data unavailable">
        {error}
      </Alert>
    );
  }

  return (
    <div className="space-y-8">
      <header>
        <p className="text-sm text-muted">Administration</p>
        <h1 className="mt-1 text-4xl">System overview</h1>
        <p className="mt-2 text-muted">A read-only view of users, analyses, and generated routines.</p>
      </header>

      <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
        <StatCard icon={Users} label="Total users" value={stats?.total_users ?? 0} />
        <StatCard icon={Activity} label="Total analyses" value={stats?.total_analyses ?? 0} />
        <StatCard icon={BarChart3} label="Recommendations" value={stats?.total_recommendations ?? 0} />
        <StatCard icon={Shield} label="Pending model analyses" value={stats?.pending_analyses ?? 0} />
      </div>

      <div className="grid gap-6 xl:grid-cols-2">
        <Card>
          <CardTitle subtitle="Most recent accounts">Users</CardTitle>
          <div className="mt-5 overflow-x-auto">
            <table className="w-full text-left text-sm">
              <thead className="text-xs uppercase tracking-wide text-muted">
                <tr className="border-b border-beige/70">
                  <th className="py-2 pr-4 font-medium">Name</th>
                  <th className="py-2 pr-4 font-medium">Email</th>
                  <th className="py-2 font-medium">Role</th>
                </tr>
              </thead>
              <tbody>
                {users.map((user) => (
                  <tr key={user.id} className="border-b border-beige/50 last:border-0">
                    <td className="py-3 pr-4 text-ink">{user.full_name}</td>
                    <td className="py-3 pr-4 text-muted">{user.email}</td>
                    <td className="py-3">
                      <Badge tone={user.is_admin ? 'sage' : 'beige'}>{user.is_admin ? 'Admin' : 'User'}</Badge>
                    </td>
                  </tr>
                ))}
                {!users.length && (
                  <tr>
                    <td className="py-4 text-muted" colSpan={3}>No users found.</td>
                  </tr>
                )}
              </tbody>
            </table>
          </div>
        </Card>

        <Card>
          <CardTitle subtitle="Most recent uploads">Analyses</CardTitle>
          <div className="mt-5 overflow-x-auto">
            <table className="w-full text-left text-sm">
              <thead className="text-xs uppercase tracking-wide text-muted">
                <tr className="border-b border-beige/70">
                  <th className="py-2 pr-4 font-medium">ID</th>
                  <th className="py-2 pr-4 font-medium">User</th>
                  <th className="py-2 pr-4 font-medium">Status</th>
                  <th className="py-2 font-medium">Date</th>
                </tr>
              </thead>
              <tbody>
                {analyses.map((item) => (
                  <tr key={item.id} className="border-b border-beige/50 last:border-0">
                    <td className="py-3 pr-4 text-ink">#{item.id}</td>
                    <td className="py-3 pr-4 text-muted">{item.user_email}</td>
                    <td className="py-3 pr-4">
                      <Badge tone={item.status === 'pending_model' ? 'warn' : 'sage'}>{item.status}</Badge>
                    </td>
                    <td className="py-3 text-muted">{new Date(item.created_at).toLocaleDateString()}</td>
                  </tr>
                ))}
                {!analyses.length && (
                  <tr>
                    <td className="py-4 text-muted" colSpan={4}>No analyses yet.</td>
                  </tr>
                )}
              </tbody>
            </table>
          </div>
        </Card>
      </div>

      <Card>
        <CardTitle subtitle="Most recent generated routines">Recommendations</CardTitle>
        <div className="mt-5 overflow-x-auto">
          <table className="w-full text-left text-sm">
            <thead className="text-xs uppercase tracking-wide text-muted">
              <tr className="border-b border-beige/70">
                <th className="py-2 pr-4 font-medium">ID</th>
                <th className="py-2 pr-4 font-medium">Analysis</th>
                <th className="py-2 pr-4 font-medium">User</th>
                <th className="py-2 font-medium">Created</th>
              </tr>
            </thead>
            <tbody>
              {recommendations.map((item) => (
                <tr key={item.id} className="border-b border-beige/50 last:border-0">
                  <td className="py-3 pr-4 text-ink">#{item.id}</td>
                  <td className="py-3 pr-4 text-muted">#{item.analysis_id}</td>
                  <td className="py-3 pr-4 text-muted">{item.user_id}</td>
                  <td className="py-3 text-muted">{new Date(item.created_at).toLocaleDateString()}</td>
                </tr>
              ))}
              {!recommendations.length && (
                <tr>
                  <td className="py-4 text-muted" colSpan={4}>No recommendations yet.</td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </Card>

      <p className="text-xs text-muted">
        Stats generated {stats?.generated_at ? new Date(stats.generated_at).toLocaleString() : '—'}.
      </p>
    </div>
  );
}
