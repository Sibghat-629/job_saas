interface Props {
  score: number;
  decision?: string;
}

export default function ScoreBadge({ score, decision }: Props) {
  const getColor = () => {
    if (decision === "SHORTLIST") return "bg-green-100 text-green-800";
    if (decision === "REVIEW") return "bg-yellow-100 text-yellow-800";
    if (decision === "REJECT") return "bg-red-100 text-red-800";
    if (score >= 75) return "bg-green-100 text-green-800";
    if (score >= 60) return "bg-yellow-100 text-yellow-800";
    return "bg-red-100 text-red-800";
  };

  return (
    <span className={`inline-flex items-center px-3 py-1 rounded-full text-sm font-medium ${getColor()}`}>
      {score}/100
    </span>
  );
}
