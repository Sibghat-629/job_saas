import React, { useEffect, useState } from "react";

interface AgentEvent {
  agent: string;
  event: string;
  message: string;
  decision?: string;
}

interface AgentStreamProps {
  candidateId: string;
  jobId: string;
}

export const AgentStream: React.FC<AgentStreamProps> = ({
  candidateId,
  jobId,
}) => {
  const [events, setEvents] = useState<AgentEvent[]>([]);
  const [isStreaming, setIsStreaming] = useState(true);

  useEffect(() => {
    const eventSource = new EventSource(
      `/api/events/stream/match/${candidateId}/${jobId}`
    );

    eventSource.onmessage = (e) => {
      try {
        const data = JSON.parse(e.data);
        setEvents((prev) => [...prev, data]);
      } catch (err) {
        console.error("Failed to parse event:", err);
      }
    };

    eventSource.onerror = () => {
      setIsStreaming(false);
      eventSource.close();
    };

    return () => eventSource.close();
  }, [candidateId, jobId]);

  return (
    <div className="space-y-3 p-4 bg-slate-50 rounded-lg border border-slate-200">
      <div className="flex items-center justify-between">
        <h3 className="font-semibold text-slate-900">Agent Activity</h3>
        {isStreaming && (
          <div className="flex items-center gap-2">
            <div className="animate-pulse w-2 h-2 bg-green-500 rounded-full"></div>
            <span className="text-sm text-slate-600">Processing...</span>
          </div>
        )}
      </div>

      <div className="space-y-2 max-h-96 overflow-y-auto">
        {events.map((event, idx) => (
          <div
            key={idx}
            className={`p-2 rounded text-sm transition-colors ${
              event.event === "started"
                ? "bg-blue-50 text-blue-700 border-l-2 border-blue-400"
                : event.event === "completed"
                  ? "bg-green-50 text-green-700 border-l-2 border-green-400"
                  : "bg-slate-100 text-slate-700 border-l-2 border-slate-300"
            }`}
          >
            <div className="flex items-center gap-2">
              <span className="font-mono text-xs px-2 py-0.5 bg-opacity-20 bg-current rounded">
                {event.agent}
              </span>
              <span className="flex-1">{event.message}</span>
              {event.decision && (
                <span className="px-2 py-1 bg-green-100 text-green-800 rounded text-xs font-semibold">
                  {event.decision}
                </span>
              )}
            </div>
          </div>
        ))}
      </div>

      {!isStreaming && events.length > 0 && (
        <div className="p-2 bg-green-100 text-green-800 rounded text-sm font-medium">
          ✓ Evaluation complete
        </div>
      )}
    </div>
  );
};

export default AgentStream;
