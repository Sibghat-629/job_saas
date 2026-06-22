import { useEffect, useState } from "react";
import JobCard from "../components/JobCard";
import CandidateCard from "../components/CandidateCard";
import ScoreBadge from "../components/ScoreBadge";

interface Job {
  id: string;
  title: string;
  company: string;
  seniority_level?: string;
  required_skills: string[];
  created_at: string;
}

interface Candidate {
  id: string;
  name: string;
  skills: string[];
  experience_years: number;
  experience_roles: string[];
  created_at: string;
}

interface PipelineItem {
  id: string;
  job_id: string;
  candidate_id: string;
  score: number;
  decision: string;
  decision_reasoning: string;
  created_at: string;
}

export default function Dashboard() {
  const [jobs, setJobs] = useState<Job[]>([]);
  const [candidates, setCandidates] = useState<Candidate[]>([]);
  const [pipeline, setPipeline] = useState<PipelineItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [jobIdInput, setJobIdInput] = useState("");
  const [candidateIdInput, setCandidateIdInput] = useState("");
  const [matchLoading, setMatchLoading] = useState(false);
  const [matchResult, setMatchResult] = useState<any>(null);

  useEffect(() => {
    Promise.all([
      fetch("/api/jobs").then((r) => r.json()),
      fetch("/api/candidates").then((r) => r.json()),
      fetch("/api/pipeline").then((r) => r.json()),
    ]).then(([jobsData, candidatesData, pipelineData]) => {
      setJobs(jobsData);
      setCandidates(candidatesData);
      setPipeline(pipelineData);
      setLoading(false);
    });
  }, []);

  const handleMatch = async () => {
    if (!jobIdInput || !candidateIdInput) return;
    setMatchLoading(true);
    setMatchResult(null);
    try {
      const res = await fetch("/api/pipeline/match", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ job_id: jobIdInput, candidate_id: candidateIdInput }),
      });
      const data = await res.json();
      setMatchResult(data);
      const pipelineRes = await fetch("/api/pipeline").then((r) => r.json());
      setPipeline(pipelineRes);
    } catch (e) {
      alert("Match failed. Check console.");
    }
    setMatchLoading(false);
  };

  if (loading) return <div className="text-center py-20 text-gray-500">Loading...</div>;

  const shortlisted = pipeline.filter((p) => p.decision === "SHORTLIST").length;
  const review = pipeline.filter((p) => p.decision === "REVIEW").length;
  const rejected = pipeline.filter((p) => p.decision === "REJECT").length;

  return (
    <div className="space-y-8">
      {/* Stats */}
      <div className="grid grid-cols-1 sm:grid-cols-4 gap-4">
        <div className="bg-white rounded-lg border border-gray-200 p-4">
          <p className="text-2xl font-bold text-gray-900">{jobs.length}</p>
          <p className="text-sm text-gray-500">Jobs</p>
        </div>
        <div className="bg-white rounded-lg border border-gray-200 p-4">
          <p className="text-2xl font-bold text-gray-900">{candidates.length}</p>
          <p className="text-sm text-gray-500">Candidates</p>
        </div>
        <div className="bg-white rounded-lg border border-gray-200 p-4">
          <p className="text-2xl font-bold text-gray-900">{pipeline.length}</p>
          <p className="text-sm text-gray-500">Total Matches</p>
        </div>
        <div className="bg-white rounded-lg border border-gray-200 p-4">
          <p className="text-2xl font-bold text-green-600">{shortlisted}</p>
          <p className="text-sm text-gray-500">Shortlisted</p>
        </div>
      </div>

      {/* Quick Match */}
      <div className="bg-white rounded-lg border border-gray-200 p-6">
        <h2 className="text-lg font-semibold mb-4">Quick Match</h2>
        <div className="flex flex-wrap gap-3 items-end">
          <div>
            <label className="block text-xs text-gray-500 mb-1">Job ID</label>
            <select
              className="border border-gray-300 rounded px-3 py-2 text-sm w-64"
              value={jobIdInput}
              onChange={(e) => setJobIdInput(e.target.value)}
            >
              <option value="">Select job...</option>
              {jobs.map((j) => (
                <option key={j.id} value={j.id}>
                  {j.title} ({j.id.slice(0, 8)}...)
                </option>
              ))}
            </select>
          </div>
          <div>
            <label className="block text-xs text-gray-500 mb-1">Candidate ID</label>
            <select
              className="border border-gray-300 rounded px-3 py-2 text-sm w-64"
              value={candidateIdInput}
              onChange={(e) => setCandidateIdInput(e.target.value)}
            >
              <option value="">Select candidate...</option>
              {candidates.map((c) => (
                <option key={c.id} value={c.id}>
                  {c.name} ({c.id.slice(0, 8)}...)
                </option>
              ))}
            </select>
          </div>
          <button
            onClick={handleMatch}
            disabled={matchLoading || !jobIdInput || !candidateIdInput}
            className="bg-blue-600 text-white px-4 py-2 rounded text-sm hover:bg-blue-700 disabled:opacity-50"
          >
            {matchLoading ? "Matching..." : "Run Match"}
          </button>
        </div>

        {matchResult && (
          <div className="mt-4 p-4 bg-gray-50 rounded-lg">
            <div className="flex items-center gap-3 mb-2">
              <span className="font-semibold">Score:</span>
              <ScoreBadge score={matchResult.score} decision={matchResult.decision} />
              <span className={`font-semibold ${matchResult.decision === "SHORTLIST" ? "text-green-600" : matchResult.decision === "REVIEW" ? "text-yellow-600" : "text-red-600"}`}>
                {matchResult.decision}
              </span>
            </div>
            <p className="text-sm text-gray-600">{matchResult.decision_reasoning}</p>
            {matchResult.interview_questions && (
              <details className="mt-3">
                <summary className="text-sm text-blue-600 cursor-pointer">View Interview Questions</summary>
                <ul className="mt-2 space-y-1">
                  {matchResult.interview_questions.map((q: string, i: number) => (
                    <li key={i} className="text-sm text-gray-700">Q{i + 1}: {q}</li>
                  ))}
                </ul>
              </details>
            )}
            {matchResult.email_content && (
              <details className="mt-3">
                <summary className="text-sm text-blue-600 cursor-pointer">View Email</summary>
                <pre className="mt-2 text-sm text-gray-600 whitespace-pre-wrap bg-white p-3 rounded border">
                  {matchResult.email_content}
                </pre>
              </details>
            )}
          </div>
        )}
      </div>

      {/* Pipeline */}
      <div id="pipeline">
        <h2 className="text-lg font-semibold mb-4">Pipeline ({pipeline.length})</h2>
        <div className="space-y-3">
          {pipeline.map((item) => (
            <div key={item.id} className="bg-white rounded-lg border border-gray-200 p-4">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium">Job: {item.job_id.slice(0, 8)}...</p>
                  <p className="text-xs text-gray-500">Candidate: {item.candidate_id.slice(0, 8)}...</p>
                </div>
                <div className="flex items-center gap-3">
                  <ScoreBadge score={item.score} decision={item.decision} />
                  <span className={`text-sm font-medium ${item.decision === "SHORTLIST" ? "text-green-600" : item.decision === "REVIEW" ? "text-yellow-600" : "text-red-600"}`}>
                    {item.decision}
                  </span>
                </div>
              </div>
              {item.decision_reasoning && (
                <p className="text-xs text-gray-500 mt-2">{item.decision_reasoning}</p>
              )}
            </div>
          ))}
          {pipeline.length === 0 && (
            <p className="text-sm text-gray-400 text-center py-8">No matches yet. Use the Quick Match tool above.</p>
          )}
        </div>
      </div>

      {/* Jobs */}
      <div id="jobs">
        <h2 className="text-lg font-semibold mb-4">Jobs ({jobs.length})</h2>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
          {jobs.map((job) => (
            <JobCard key={job.id} job={job} />
          ))}
        </div>
      </div>

      {/* Candidates */}
      <div id="candidates">
        <h2 className="text-lg font-semibold mb-4">Candidates ({candidates.length})</h2>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
          {candidates.map((candidate) => (
            <CandidateCard key={candidate.id} candidate={candidate} />
          ))}
        </div>
      </div>
    </div>
  );
}
