import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import api from '../services/api';
import { motion } from 'framer-motion';
import { FileText, Save, MapPin, Briefcase, DollarSign, GraduationCap, Upload } from 'lucide-react';
import './ProfileForm.css';

const ProfileForm = () => {
  const { user, setUser } = useAuth();
  const navigate = useNavigate();
  const [formData, setFormData] = useState({
    skills: user?.skills || '',
    location: user?.location || '',
    experience: user?.experience || 0,
    field: user?.field || '',
    expected_salary: user?.expected_salary || 0,
    education: user?.education || '',
  });
  const [cvFile, setCvFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState('');

  const handleFileChange = (e) => {
    setCvFile(e.target.files[0]);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setMessage('');

    const data = new FormData();
    Object.keys(formData).forEach(key => data.append(key, formData[key]));
    if (cvFile) data.append('cv', cvFile);

    try {
      const res = await api.post('profile/', data, {
        headers: { 'Content-Type': 'multipart/form-data' }
      });
      setUser(res.data);
      setMessage('Profile updated successfully!');
      setTimeout(() => navigate('/dashboard'), 1500);
    } catch (err) {
      setMessage('Error updating profile. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="profile-container">
      <motion.div 
        initial={{ opacity: 0, scale: 0.95 }}
        animate={{ opacity: 1, scale: 1 }}
        className="profile-card"
      >
        <div className="profile-header">
          <UserIcon size={32} />
          <h1>Complete Your Profile</h1>
          <p>This helps us find the best jobs for you.</p>
        </div>

        <form onSubmit={handleSubmit} className="profile-form">
          <div className="form-grid">
            <div className="input-group">
              <label><Briefcase size={16} /> Field</label>
              <input
                type="text"
                placeholder="e.g. Software Engineering"
                value={formData.field}
                onChange={(e) => setFormData({ ...formData, field: e.target.value })}
              />
            </div>
            <div className="input-group">
              <label><MapPin size={16} /> Location</label>
              <input
                type="text"
                placeholder="e.g. New York, Remote"
                value={formData.location}
                onChange={(e) => setFormData({ ...formData, location: e.target.value })}
              />
            </div>
            <div className="input-group">
              <label><FileText size={16} /> Skills (Comma separated)</label>
              <input
                type="text"
                placeholder="e.g. React, Python, SQL"
                value={formData.skills}
                onChange={(e) => setFormData({ ...formData, skills: e.target.value })}
              />
            </div>
            <div className="input-group">
              <label><Briefcase size={16} /> Experience (Years)</label>
              <input
                type="number"
                value={formData.experience}
                onChange={(e) => setFormData({ ...formData, experience: e.target.value })}
              />
            </div>
            <div className="input-group">
              <label><DollarSign size={16} /> Expected Salary</label>
              <input
                type="number"
                value={formData.expected_salary}
                onChange={(e) => setFormData({ ...formData, expected_salary: e.target.value })}
              />
            </div>
            <div className="input-group">
              <label><GraduationCap size={16} /> Education</label>
              <input
                type="text"
                placeholder="e.g. Bachelor's in CS"
                value={formData.education}
                onChange={(e) => setFormData({ ...formData, education: e.target.value })}
              />
            </div>
          </div>

          <div className="cv-upload-section">
            <label className="cv-label">
              <Upload size={20} />
              <span>{cvFile ? cvFile.name : 'Upload CV (PDF) to auto-extract skills'}</span>
              <input type="file" onChange={handleFileChange} accept=".pdf" hidden />
            </label>
          </div>

          {message && <div className={`message ${message.includes('Error') ? 'error' : 'success'}`}>{message}</div>}

          <button type="submit" className="save-button" disabled={loading}>
            {loading ? 'Saving...' : <><Save size={20} /> Save Profile</>}
          </button>
        </form>
      </motion.div>
    </div>
  );
};

// Simple User Icon as it's missing in the local scope from previous page but available in lucide-react
import { User as UserIcon } from 'lucide-react';

export default ProfileForm;
