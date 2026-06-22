import { useEffect, useState } from "react";
import { useRouter } from "next/router";
import Link from "next/link";

interface Candidate {
  id: string;
  name: string;
  email: string;
  skills: string[];
  experience_years: number;
  experience_roles: string[];
  education: string[];
  projects: string[];
  tools: string[];
  created_at: string;
}

export default function CandidateDetail() {
  const router = useRouter();
  const { id } = router.query;
  const [candidate, setCandidate] = useState<Candidate | null>(null);

  useEffect(() => {
    if (id) {
      fetch(`/api/candidates/${id}`)
        .then((r) => r.json())
        .then(setCandidate);
    }
  }, [id]);

  if (!candidate) return <div className="text-center py-20 text-gray-500">Loading...</div>;

  return (
    <div className="max-w-3xl">
      <Link href="/" className="text-sm text-blue-600 hover:underline mb-4 inline-block">
        &larr; Back to Dashboard
      </Link>

      <h1 className="text-2xl font-bold text-gray-900">{candidate.name || "Unknown"}</h1>
      {candidate.email && <p className="text-gray-500 mt-1">{candidate.email}</p>}
      <p className="text-sm text-gray-500 mt-1">{candidate.experience_years} years of experience</p>

      <div className="mt-6 space-y-6">
        <div>
          <h2 className="text-lg font-semibold mb-2">Skills</h2>
          <div className="flex flex-wrap gap-2">
            {candidate.skills.map((s) => (
              <span key={s} className="bg-purple-100 text-purple-700 px-3 py-1 rounded text-sm">
                {s}
              </span>
            ))}
          </div>
        </div>

        {candidate.experience_roles.length > 0 && (
          <div>
            <h2 className="text-lg font-semibold mb-2">Experience</h2>
            <ul className="space-y-2">
              {candidate.experience_roles.map((role, i) => (
                <li key={i} className="text-sm text-gray-600 bg-gray-50 p-2 rounded">{role}</li>
              ))}
            </ul>
          </div>
        )}

        {candidate.education.length > 0 && (
          <div>
            <h2 className="text-lg font-semibold mb-2">Education</h2>
            <ul className="list-disc pl-5 space-y-1">
              {candidate.education.map((edu, i) => (
                <li key={i} className="text-sm text-gray-600">{edu}</li>
              ))}
            </ul>
          </div>
        )}

        {candidate.projects.length > 0 && (
          <div>
            <h2 className="text-lg font-semibold mb-2">Projects</h2>
            <ul className="list-disc pl-5 space-y-1">
              {candidate.projects.map((proj, i) => (
                <li key={i} className="text-sm text-gray-600">{proj}</li>
              ))}
            </ul>
          </div>
        )}

        {candidate.tools.length > 0 && (
          <div>
            <h2 className="text-lg font-semibold mb-2">Tools</h2>
            <div className="flex flex-wrap gap-2">
              {candidate.tools.map((t) => (
                <span key={t} className="bg-gray-100 text-gray-600 px-2 py-0.5 rounded text-xs">
                  {t}
                </span>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
