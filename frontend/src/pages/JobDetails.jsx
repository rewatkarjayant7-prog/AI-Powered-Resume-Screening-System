import React, { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import api from '../services/api';

function JobDetails() {
    const { id } = useParams();
    const [job, setJob] = useState(null);
    const [candidates, setCandidates] = useState([]);
    const [loading, setLoading] = useState(true);

    // File upload state
    const [file, setFile] = useState(null);
    const [candidateName, setCandidateName] = useState('');
    const [email, setEmail] = useState('');
    const [phone, setPhone] = useState('');
    const [uploading, setUploading] = useState(false);

    useEffect(() => {
        fetchJobInfo();
        fetchRankings();
    }, [id]);

    const fetchJobInfo = async () => {
        try {
            const res = await api.get(`/jobs/${id}`);
            setJob(res.data);
        } catch (err) {
            console.error(err);
        }
    };

    const fetchRankings = async () => {
        try {
            const res = await api.get(`/resumes/job/${id}/ranked`);
            setCandidates(res.data);
        } catch (err) {
            console.error(err);
        } finally {
            setLoading(false);
        }
    };

    const handleUpload = async (e) => {
        e.preventDefault();
        if (!file) return;

        setUploading(true);
        const formData = new FormData();
        formData.append('candidate_name', candidateName);
        formData.append('email', email);
        formData.append('phone', phone);
        formData.append('file', file);

        try {
            await api.post(`/resumes/upload/${id}`, formData, {
                headers: { 'Content-Type': 'multipart/form-data' }
            });
            // reset and reload
            setCandidateName('');
            setEmail('');
            setPhone('');
            setFile(null);
            e.target.reset(); // Reset file input UI
            fetchRankings();
        } catch (err) {
            alert("Error uploading resume. Check console.");
            console.error(err);
        } finally {
            setUploading(false);
        }
    };

    if (loading || !job) {
        return (
            <div className="text-center py-12">
                <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600 mx-auto"></div>
            </div>
        );
    }

    return (
        <div className="fade-in max-w-6xl mx-auto space-y-6">
            <Link to="/dashboard" className="inline-flex items-center text-sm font-medium text-slate-500 hover:text-indigo-600 transition-colors">
                &larr; Back to Dashboard
            </Link>

            {/* Job Info Header */}
            <div className="bg-white p-8 rounded-2xl shadow-sm border border-slate-200">
                <h1 className="text-3xl font-extrabold text-slate-800 mb-2">{job.title}</h1>
                <div className="flex flex-wrap gap-4 text-sm text-slate-500 mb-6 font-medium">
                    {job.experience_required && <span>Experience: {job.experience_required}</span>}
                    {job.skills_required && <span>Skills: {job.skills_required}</span>}
                </div>
                <p className="text-slate-700 whitespace-pre-wrap leading-relaxed">{job.description}</p>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">

                {/* Upload Form (Left Side) */}
                <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-200 h-fit sticky top-6">
                    <h3 className="text-lg font-bold text-slate-800 mb-4 border-b border-slate-100 pb-3">Screen New Candidate</h3>
                    <form onSubmit={handleUpload} className="space-y-4">
                        <div>
                            <label className="block text-sm font-semibold text-slate-700 mb-1">Candidate Name</label>
                            <input
                                required type="text"
                                className="w-full px-4 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-indigo-500 transition-all text-sm"
                                value={candidateName} onChange={e => setCandidateName(e.target.value)}
                            />
                        </div>
                        <div>
                            <label className="block text-sm font-semibold text-slate-700 mb-1">Email (Optional)</label>
                            <input
                                type="email"
                                className="w-full px-4 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-indigo-500 transition-all text-sm"
                                value={email} onChange={e => setEmail(e.target.value)}
                            />
                        </div>
                        <div>
                            <label className="block text-sm font-semibold text-slate-700 mb-1">Resume File (PDF/DOCX)</label>
                            <input
                                required type="file" accept=".pdf,.doc,.docx"
                                className="w-full text-sm text-slate-500 file:mr-4 file:py-2 file:px-4 file:rounded-lg file:border-0 file:text-sm file:font-semibold file:bg-indigo-50 file:text-indigo-700 hover:file:bg-indigo-100 transition-all border border-slate-300 p-[2px] rounded-lg"
                                onChange={e => setFile(e.target.files[0])}
                            />
                        </div>
                        <button
                            type="submit" disabled={uploading}
                            className="w-full bg-indigo-600 text-white font-semibold py-2.5 px-4 rounded-lg shadow hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:ring-offset-2 transition-all disabled:opacity-70 disabled:cursor-not-allowed mt-2"
                        >
                            {uploading ? 'Analyzing & Scoring...' : 'Upload & Rank'}
                        </button>
                    </form>
                </div>

                {/* Ranked Candidates (Right Side) */}
                <div className="lg:col-span-2">
                    <h3 className="text-xl font-bold text-slate-800 mb-4 tracking-tight">Ranked Candidates</h3>

                    <div className="space-y-4">
                        {candidates.length === 0 ? (
                            <div className="bg-white p-12 text-center rounded-2xl border border-slate-200 border-dashed">
                                <p className="text-slate-500">No candidates uploaded yet. Screen your first resume below.</p>
                            </div>
                        ) : (
                            candidates.map((cand, idx) => (
                                <div key={cand.score_id} className={`bg-white rounded-xl shadow-sm border p-6 flex flex-col sm:flex-row items-center gap-6 transition-all hover:shadow-md ${idx === 0 ? 'border-indigo-300 ring-1 ring-indigo-50' : 'border-slate-200'}`}>
                                    {/* Score Circle */}
                                    <div className="flex-shrink-0 flex flex-col items-center justify-center h-20 w-20 rounded-full bg-slate-50 border-4 relative" style={{ borderColor: cand.similarity_score > 70 ? '#10b981' : cand.similarity_score > 40 ? '#f59e0b' : '#ef4444' }}>
                                        <span className="text-xl font-black text-slate-800">{Math.round(cand.similarity_score)}%</span>
                                    </div>

                                    {/* Details */}
                                    <div className="flex-grow text-center sm:text-left">
                                        <h4 className="text-lg font-bold text-slate-900 flex items-center justify-center sm:justify-start gap-2">
                                            {idx === 0 && <span className="text-xl" title="Top Match">🏆</span>}
                                            {cand.candidate_name}
                                        </h4>
                                        <div className="text-sm font-medium text-slate-500 mt-1 flex flex-wrap gap-x-4 justify-center sm:justify-start">
                                            {cand.email && <span>{cand.email}</span>}
                                            {cand.phone && <span>{cand.phone}</span>}
                                        </div>
                                        <p className="text-sm text-slate-600 mt-3 p-3 bg-slate-50 rounded-lg inline-block w-full text-left font-medium border border-slate-100">
                                            <span className="text-indigo-600 mr-2">💡 AI Insights:</span>
                                            {cand.explanation}
                                        </p>
                                        {cand.rejection_reason && (
                                            <p className="text-sm text-rose-600 mt-2 p-3 bg-rose-50 rounded-lg inline-block w-full text-left font-medium border border-rose-100">
                                                <span className="font-bold mr-2">⚠️ Why You Might Not Be Selected:</span>
                                                {cand.rejection_reason}
                                            </p>
                                        )}
                                    </div>
                                </div>
                            ))
                        )}
                    </div>
                </div>

            </div>
        </div>
    );
}

export default JobDetails;
