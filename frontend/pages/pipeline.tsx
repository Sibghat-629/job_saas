import { useEffect, useState } from "react";
import Layout from "../components/Layout";
import AgentOrchestratorDashboard from "../components/AgentOrchestratorDashboard";
import AgentStream from "../components/AgentStream";
import ScoreBadge from "../components/ScoreBadge";

interface Job {
  id: string;
  title: string;
  company: string;
  seniority_level?: string;
  required_skills: string[];
}

interface Candidate {
  id: string;
  name: string;
  skills: string[];
  experience_years: number;
}

interface MatchResult {
  job_id: string;
  candidate_id: string;
  score: number;
  decision: string;
  decision_reasoning: string;
  interview_questions: string[];
  email_content: string;
}

export default function PipelinePage() {
  const [jobs, setJobs] = useState<Job[]>([]);
  const [candidates, setCandidates] = useState<Candidate[]>([]);
  const [jobId, setJobId] = useState("");
  const [candidateId, setCandidateId] = useState("");
  const [matchResult, setMatchResult] = useState<MatchResult | null>(null);
  const [loading, setLoading] = useState(true);
  const [isMatching, setIsMatching] = useState(false);

  useEffect(() => {
    Promise.all([
      fetch("/api/jobs").then((r) => r.json()),
      fetch("/api/candidates").then((r) => r.json()),
    ]).then(([jobsData, candidatesData]) => {
      setJobs(jobsData);
      setCandidates(candidatesData);
      setLoading(false);
    });
  }, []);

  const handleMatch = async () => {
    if (!jobId || !candidateId) return;
    setIsMatching(true);
    setMatchResult(null);

    try {
      const res = await fetch("/api/pipeline/match", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ job_id: jobId, candidate_id: candidateId }),
      });
      const data = await res.json();
      setMatchResult(data);
    } catch (e) {
      alert("Match failed");
    }
    setIsMatching(false);
  };

  if (loading)
    return (
      <Layout>
        <div className="flex justify-center py-20">
          <p className="text-slate-500">Loading...</p>
        </div>
      </Layout>
    );

  const selectedJob = jobs.find((j) => j.id === jobId);
  const selectedCandidate = candidates.find((c) => c.id === candidateId);

  return (
    <Layout>
      <div className="space-y-6">
        <div>
          <h1 className="text-3xl font-bold text-slate-900">
            Multi-Agent Hiring Pipeline
          </h1>
          <p className="text-slate-600 mt-2">
            AI-powered candidate evaluation with specialized agents
          </p>
        </div>

        {/* Agent Orchestrator */}
        <AgentOrchestratorDashboard candidateId={candidateId} jobId={jobId} />

        {/* Evaluation Section */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          <div className="lg:col-span-2 space-y-6">
            {/* Selection */}
            <div className="bg-white rounded-lg border border-slate-200 p-6 shadow-sm">
              <h2 className="text-lg font-semibold text-slate-900 mb-4">
                Select Candidate & Job
              </h2>
              <div className="space-y-4">
                <div>
                  <label className="block text-sm font-medium text-slate-700 mb-2">
                    Job Position
                  </label>
                  <select
                    value={jobId}
                    onChange={(e) => setJobId(e.target.value)}
                    className="w-full border border-slate-300 rounded-lg px-4 py-2 text-slate-900 focus:outline-none focus:ring-2 focus:ring-blue-500"
                  >
                    <option value="">Select a job...</option>
                    {jobs.map((job) => (
                      <option key={job.id} value={job.id}>
                        {job.title} - {job.company}
                      </option>
                    ))}
                  </select>
                </div>

                <div>
                  <label className="block text-sm font-medium text-slate-700 mb-2">
                    Candidate
                  </label>
                  <select
                    value={candidateId}
                    onChange={(e) => setCandidateId(e.target.value)}
                    className="w-full border border-slate-300 rounded-lg px-4 py-2 text-slate-900 focus:outline-none focus:ring-2 focus:ring-blue-500"
                  >
                    <option value="">Select a candidate...</option>
                    {candidates.map((candidate) => (
                      <option key={candidate.id} value={candidate.id}>
                        {candidate.name} ({candidate.experience_years}y exp)
                      </option>
                    ))}
                  </select>
                </div>

                <button
                  onClick={handleMatch}
                  disabled={!jobId || !candidateId || isMatching}
                  className="w-full bg-blue-600 text-white font-semibold px-6 py-3 rounded-lg hover:bg-blue-700 disabled:opacity-50 transition"
                >
                  {isMatching ? "Evaluating with Agents..." : "Start Agent Evaluation"}
                </button>
              </div>
            </div>

            {/* Job Preview */}
            {selectedJob && (
              <div className="bg-white rounded-lg border border-slate-200 p-6 shadow-sm">
                <h3 className="font-semibold text-slate-900 mb-3">Job Details</h3>
                <div className="space-y-2 text-sm">
                  <p>
                    <span className="font-medium text-slate-700">Title:</span>{" "}
                    {selectedJob.title}
                  </p>
                  <p>
                    <span className="font-medium text-slate-700">Company:</span>{" "}
                    {selectedJob.company}
                  </p>
                  <p>
                    <span className="font-medium text-slate-700">Level:</span>{" "}
                    {selectedJob.seniority_level || "Not specified"}
                  </p>
                  <div>
                    <span className="font-medium text-slate-700">Required Skills:</span>
                    <div className="flex flex-wrap gap-2 mt-2">
                      {selectedJob.required_skills.map((skill, i) => (
                        <span
                          key={i}
                          className="px-2 py-1 bg-blue-100 text-blue-800 rounded text-xs"
                        >
                          {skill}
                        </span>
                      ))}
                    </div>
                  </div>
                </div>
              </div>
            )}

            {/* Candidate Preview */}
            {selectedCandidate && (
              <div className="bg-white rounded-lg border border-slate-200 p-6 shadow-sm">
                <h3 className="font-semibold text-slate-900 mb-3">Candidate Profile</h3>
                <div className="space-y-2 text-sm">
                  <p>
                    <span className="font-medium text-slate-700">Name:</span>{" "}
                    {selectedCandidate.name}
                  </p>
                  <p>
                    <span className="font-medium text-slate-700">Experience:</span>{" "}
                    {selectedCandidate.experience_years} years
                  </p>
                  <div>
                    <span className="font-medium text-slate-700">Skills:</span>
                    <div className="flex flex-wrap gap-2 mt-2">
                      {selectedCandidate.skills.map((skill, i) => (
                        <span
                          key={i}
                          className="px-2 py-1 bg-green-100 text-green-800 rounded text-xs"
                        >
                          {skill}
                        </span>
                      ))}
                    </div>
                  </div>
                </div>
              </div>
            )}

            {/* Agent Stream */}
            {isMatching && jobId && candidateId && (
              <AgentStream candidateId={candidateId} jobId={jobId} />
            )}
          </div>

          {/* Results Sidebar */}
          <div className="lg:col-span-1">
            {matchResult && (
              <div className="space-y-4 sticky top-6">
                <div className="bg-white rounded-lg border border-slate-200 p-6 shadow-sm">
                  <h3 className="font-semibold text-slate-900 mb-4">Evaluation Result</h3>

                  <div className="space-y-4">
                    {/* Score */}
                    <div className="flex items-center justify-between">
                      <span className="text-slate-700 font-medium">Match Score:</span>
                      <ScoreBadge
                        score={matchResult.score}
                        decision={matchResult.decision}
                      />
                    </div>

                    {/* Decision */}
                    <div className="flex items-center justify-between">
                      <span className="text-slate-700 font-medium">Decision:</span>
                      <span
                        className={`px-3 py-1 rounded-full text-sm font-semibold ${
                          matchResult.decision === "SHORTLIST"
                            ? "bg-green-100 text-green-800"
                            : matchResult.decision === "REVIEW"
                              ? "bg-yellow-100 text-yellow-800"
                              : "bg-red-100 text-red-800"
                        }`}
                      >
                        {matchResult.decision}
                      </span>
                    </div>

                    {/* Reasoning */}
                    <div className="border-t pt-4">
                      <p className="text-xs font-medium text-slate-700 mb-2">
                        Agent Reasoning:
                      </p>
                      <p className="text-sm text-slate-600 leading-relaxed">
                        {matchResult.decision_reasoning}
                      </p>
                    </div>

                    {/* Interview Questions */}
                    {matchResult.interview_questions.length > 0 && (
                      <div className="border-t pt-4">
                        <p className="text-xs font-medium text-slate-700 mb-2">
                          Interview Questions:
                        </p>
                        <ul className="space-y-2">
                          {matchResult.interview_questions.slice(0, 3).map((q, i) => (
                            <li key={i} className="text-xs text-slate-600">
                              <span className="font-semibold text-slate-700">
                                Q{i + 1}:{" "}
                              </span>
                              {q}
                            </li>
                          ))}
                        </ul>
                        {matchResult.interview_questions.length > 3 && (
                          <p className="text-xs text-blue-600 mt-2">
                            +{matchResult.interview_questions.length - 3} more questions
                          </p>
                        )}
                      </div>
                    )}
                  </div>
                </div>
              </div>
            )}
          </div>
        </div>
      </div>
    </Layout>
  );
}
