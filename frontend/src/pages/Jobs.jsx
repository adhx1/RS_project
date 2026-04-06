import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import api from '../services/api';
import { motion } from 'framer-motion';
import { Briefcase, MapPin, DollarSign, Search, ArrowLeft } from 'lucide-react';
import './Jobs.css';

const Jobs = () => {
  const [jobs, setJobs] = useState([]);
  const [loading, setLoading] = useState(true);
  const [searchTerm, setSearchTerm] = useState('');

  useEffect(() => {
    fetchJobs();
  }, []);

  const fetchJobs = async () => {
    try {
      const res = await api.get('jobs/');
      setJobs(res.data);
    } catch (err) {
      console.error('Failed to fetch jobs');
    } finally {
      setLoading(false);
    }
  };

  const filteredJobs = jobs.filter(job => 
    job.title.toLowerCase().includes(searchTerm.toLowerCase()) ||
    job.skills_required.toLowerCase().includes(searchTerm.toLowerCase()) ||
    job.location.toLowerCase().includes(searchTerm.toLowerCase())
  );

  return (
    <div className="jobs-page-container">
      <header className="jobs-header">
        <Link to="/dashboard" className="back-link">
          <ArrowLeft size={20} />
          Back to Dashboard
        </Link>
        <h1>All Available Jobs</h1>
      </header>

      <div className="search-section">
        <div className="search-bar">
          <Search size={20} />
          <input 
            type="text" 
            placeholder="Search by title, skills, or location..." 
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
          />
        </div>
      </div>

      <main className="jobs-list-content">
        {loading ? (
          <div className="loading">Loading jobs...</div>
        ) : filteredJobs.length === 0 ? (
          <div className="no-results">No jobs found matching your search.</div>
        ) : (
          <div className="jobs-grid">
            {filteredJobs.map((job) => (
              <motion.div 
                key={job.id}
                initial={{ opacity: 0, y: 10 }}
                animate={{ opacity: 1, y: 0 }}
                className="job-card"
              >
                <h3>{job.title}</h3>
                <div className="job-details">
                  <p><MapPin size={14} /> {job.location}</p>
                  <p><DollarSign size={14} /> ${job.salary.toLocaleString()}</p>
                  <p><Briefcase size={14} /> {job.experience} yrs exp</p>
                </div>
                <div className="skills-tags">
                  {job.skills_required.split(',').map(skill => (
                    <span key={skill} className="skill-tag">{skill.trim()}</span>
                  ))}
                </div>
                <button className="apply-button">View Details</button>
              </motion.div>
            ))}
          </div>
        )}
      </main>
    </div>
  );
};

export default Jobs;
