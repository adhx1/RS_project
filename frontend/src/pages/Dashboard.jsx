import React, { useState, useEffect } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import api from '../services/api';
import { motion } from 'framer-motion';
import { LogOut, User as UserIcon, Briefcase, MapPin, DollarSign, CheckCircle, AlertCircle, RefreshCw } from 'lucide-react';
import './Dashboard.css';

const Dashboard = () => {
  const { user, logout } = useAuth();
  const [recommendations, setRecommendations] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const navigate = useNavigate();

  useEffect(() => {
    fetchRecommendations();
  }, []);

  const fetchRecommendations = async () => {
    setLoading(true);
    try {
      const res = await api.get('recommendations/');
      if (Array.isArray(res.data)) {
        setRecommendations(res.data);
      } else {
        setError(res.data.message || 'No recommendations found.');
      }
    } catch (err) {
      setError('Failed to fetch recommendations.');
    } finally {
      setLoading(false);
    }
  };

  const handleLogout = () => {
    logout();
    navigate('/auth');
  };

  return (
    <div className="dashboard-container">
      <header className="dashboard-header">
        <div className="header-left">
          <Briefcase className="logo" size={24} />
          <span>JobFinder</span>
        </div>
        <div className="header-right">
          <Link to="/profile" className="profile-link">
            <UserIcon size={20} />
            Profile
          </Link>
          <button onClick={handleLogout} className="logout-button">
            <LogOut size={20} />
            Logout
          </button>
        </div>
      </header>

      <main className="dashboard-content">
        <motion.section 
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          className="welcome-section"
        >
          <h1>Hello, {user?.username || 'User'}! 👋</h1>
          <p>We've found some jobs that match your profile.</p>
        </motion.section>

        <section className="recommendations-section">
          <div className="section-header">
            <h2>Recommended for You</h2>
            <button onClick={fetchRecommendations} className="refresh-button">
              <RefreshCw size={16} />
              Refresh
            </button>
          </div>

          {loading ? (
            <div className="loading-spinner">Loading recommendations...</div>
          ) : error ? (
            <div className="error-message">
              <AlertCircle size={24} />
              <p>{error}</p>
              {error.includes('profile') && <Link to="/profile">Update Profile</Link>}
            </div>
          ) : recommendations.length === 0 ? (
            <div className="no-data">No jobs found matching your profile yet.</div>
          ) : (
            <div className="jobs-grid">
              {recommendations.map((job) => (
                <motion.div 
                  key={job.id} 
                  initial={{ opacity: 0, scale: 0.9 }}
                  whileInView={{ opacity: 1, scale: 1 }}
                  className="job-card"
                >
                  <div className="match-badge">
                    {job.match_percentage}% Match
                  </div>
                  <h3>{job.title}</h3>
                  <div className="job-details">
                    <p><MapPin size={14} /> {job.location}</p>
                    <p><DollarSign size={14} /> ${job.salary.toLocaleString()}</p>
                    <p><Briefcase size={14} /> {job.experience} yrs exp required</p>
                  </div>
                  <div className="skills-tags">
                    {job.skills_required.split(',').map(skill => (
                      <span key={skill} className="skill-tag">{skill.trim()}</span>
                    ))}
                  </div>
                  <button className="apply-button">Apply Now</button>
                </motion.div>
              ))}
            </div>
          )}
        </section>
      </main>
    </div>
  );
};

export default Dashboard;
