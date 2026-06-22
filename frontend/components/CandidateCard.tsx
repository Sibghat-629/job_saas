import Link from "next/link";

interface Candidate {
  id: string;
  name: string;
  skills: string[];
  experience_years: number;
  experience_roles: string[];
  created_at: string;
}

export default function CandidateCard({ candidate }: { candidate: Candidate }) {
  return (
    <Link href={`/candidates/${candidate.id}`}>
      <div className="bg-white rounded-lg border border-gray-200 p-6 hover:shadow-md transition-shadow">
        <h3 className="text-lg font-semibold text-gray-900">{candidate.name || "Unknown"}</h3>
        <p className="text-sm text-gray-500 mt-1">
          {candidate.experience_years} yrs exp · {candidate.experience_roles?.length || 0} roles
        </p>
        <div className="mt-3 flex flex-wrap gap-1">
          {candidate.skills.slice(0, 6).map((skill) => (
            <span key={skill} className="text-xs bg-purple-100 text-purple-700 px-2 py-0.5 rounded">
              {skill}
            </span>
          ))}
          {candidate.skills.length > 6 && (
            <span className="text-xs text-gray-400">+{candidate.skills.length - 6}</span>
          )}
        </div>
      </div>
    </Link>
  );
}
