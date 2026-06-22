import Link from "next/link";

interface Job {
  id: string;
  title: string;
  company: string;
  seniority_level?: string;
  required_skills: string[];
  created_at: string;
}

export default function JobCard({ job }: { job: Job }) {
  return (
    <Link href={`/jobs/${job.id}`}>
      <div className="bg-white rounded-lg border border-gray-200 p-6 hover:shadow-md transition-shadow">
        <h3 className="text-lg font-semibold text-gray-900">{job.title}</h3>
        <p className="text-sm text-gray-500 mt-1">{job.company}</p>
        {job.seniority_level && (
          <span className="inline-block mt-2 text-xs bg-blue-100 text-blue-700 px-2 py-0.5 rounded">
            {job.seniority_level}
          </span>
        )}
        <div className="mt-3 flex flex-wrap gap-1">
          {job.required_skills.slice(0, 5).map((skill) => (
            <span key={skill} className="text-xs bg-gray-100 text-gray-600 px-2 py-0.5 rounded">
              {skill}
            </span>
          ))}
          {job.required_skills.length > 5 && (
            <span className="text-xs text-gray-400">+{job.required_skills.length - 5}</span>
          )}
        </div>
      </div>
    </Link>
  );
}
