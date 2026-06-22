import { useState } from "react";

interface Props {
  email: string;
}

export default function EmailPreview({ email }: Props) {
  const [copied, setCopied] = useState(false);

  if (!email) return null;

  const handleCopy = () => {
    navigator.clipboard.writeText(email);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <div className="bg-gray-50 border border-gray-200 rounded-lg p-4">
      <div className="flex justify-between items-center mb-2">
        <h4 className="text-sm font-medium text-gray-700">Email Preview</h4>
        <button
          onClick={handleCopy}
          className="text-xs text-blue-600 hover:text-blue-800"
        >
          {copied ? "Copied!" : "Copy"}
        </button>
      </div>
      <pre className="text-sm text-gray-600 whitespace-pre-wrap font-sans">
        {email}
      </pre>
    </div>
  );
}
