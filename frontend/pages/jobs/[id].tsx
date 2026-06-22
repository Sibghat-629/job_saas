import { useEffect, useState } from "react";
import { useRouter } from "next/router";
import Link from "next/link";

interface Job {
  id: string;
  title: string;
  company: string;
  description: string;
  required_skills: string[];
  preferred_skills: string[];
  seniority_level: string;
  responsibilities: string[];
  created_at: string;
}

export default function JobDetail() {
  const router = useRouter();
  const { id } = router.query;
  const [job, setJob] = useState<Job | null>(null);

  useEffect(() => {
    if (id) {
      fetch(`/api/jobs/${id}`)
        .then((r) => r.json())
        .then(setJob);
    }
  }, [id]);

  if (!job) return <div className="text-center py-20 text-gray-500">Loading...</div>;

  return (
    <div className="max-w-3xl">
      <Link href="/" className="text-sm text-blue-600 hover:underline mb-4 inline-block">
        &larr; Back to Dashboard
      </Link>
      <h1 className="text-2xl font-bold text-gray-900">{job.title}</h1>
      <p className="text-gray-500 mt-1">{job.company} · {job.seniority_level}</p>

      <div className="mt-6 space-y-6">
        <div>
          <h2 className="text-lg font-semibold mb-2">Required Skills</h2>
          <div className="flex flex-wrap gap-2">
            {job.required_skills.map((s) => (
              <span key={s} className="bg-blue-100 text-blue-700 px-3 py-1 rounded text-sm">
                {s}
              </span>
            ))}
          </div>
        </div>

        {job.preferred_skills.length > 0 && (
          <div>
            <h2 className="text-lg font-semibold mb-2">Preferred Skills</h2>
            <div className="flex flex-wrap gap-2">
              {job.preferred_skills.map((s) => (
                <span key={s} className="bg-gray-100 text-gray-600 px-3 py-1 rounded text-sm">
                  {s}
                </span>
              ))}
            </div>
          </div>
        )}

        <div>
          <h2 className="text-lg font-semibold mb-2">Job Description</h2>
          <p className="text-sm text-gray-600 whitespace-pre-wrap">{job.description}</p>
        </div>

        {job.responsibilities.length > 0 && (
          <div>
            <h2 className="text-lg font-semibold mb-2">Responsibilities</h2>
            <ul className="list-disc pl-5 space-y-1">
              {job.responsibilities.map((r, i) => (
                <li key={i} className="text-sm text-gray-600">{r}</li>
              ))}
            </ul>
          </div>
        )}
      </div>
    </div>
  );
}
