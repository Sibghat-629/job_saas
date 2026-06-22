import React, { useEffect, useState } from "react";

interface Agent {
  name: string;
  role: string;
  status: "idle" | "working" | "completed";
  lastUpdate?: string;
}

interface AgentOrchestratorDashboardProps {
  candidateId?: string;
  jobId?: string;
}

export const AgentOrchestratorDashboard: React.FC<
  AgentOrchestratorDashboardProps
> = ({ candidateId, jobId }) => {
  const [agents, setAgents] = useState<Agent[]>([
    {
      name: "JD Analyzer",
      role: "Job Description Analyzer",
      status: "idle",
    },
    {
      name: "Resume Parser",
      role: "Resume Analyzer",
      status: "idle",
    },
    {
      name: "Matcher",
      role: "Candidate Matcher",
      status: "idle",
    },
    {
      name: "Decision Engine",
      role: "Hiring Decision Maker",
      status: "idle",
    },
    {
      name: "Interview Gen",
      role: "Interview Coordinator",
      status: "idle",
    },
  ]);

  useEffect(() => {
    if (!candidateId || !jobId) return;

    const ws = new WebSocket("ws://localhost:8000/api/events/ws/agent-updates");

    ws.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);
        if (data.agent) {
          setAgents((prev) =>
            prev.map((agent) =>
              agent.name.toLowerCase().includes(data.agent.toLowerCase())
                ? {
                    ...agent,
                    status: data.event === "started" ? "working" : "completed",
                    lastUpdate: new Date().toLocaleTimeString(),
                  }
                : agent
            )
          );
        }
      } catch (err) {
        console.error("WebSocket message error:", err);
      }
    };

    return () => ws.close();
  }, [candidateId, jobId]);

  const getStatusColor = (status: string) => {
    switch (status) {
      case "completed":
        return "bg-green-100 text-green-800";
      case "working":
        return "bg-blue-100 text-blue-800";
      default:
        return "bg-slate-100 text-slate-800";
    }
  };

  const getStatusIcon = (status: string) => {
    switch (status) {
      case "completed":
        return "✓";
      case "working":
        return "⟳";
      default:
        return "○";
    }
  };

  return (
    <div className="p-6 bg-white rounded-lg border border-slate-200 shadow-sm">
      <div className="mb-6">
        <h2 className="text-2xl font-bold text-slate-900">Agent Orchestrator</h2>
        <p className="text-sm text-slate-600 mt-1">
          Multi-agent hiring evaluation system
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-4">
        {agents.map((agent) => (
          <div
            key={agent.name}
            className={`p-4 rounded-lg border border-slate-200 transition-all ${
              agent.status === "working" ? "ring-2 ring-blue-400" : ""
            }`}
          >
            <div className="flex items-start justify-between mb-3">
              <div className="flex-1">
                <h3 className="font-semibold text-slate-900 text-sm">
                  {agent.name}
                </h3>
                <p className="text-xs text-slate-600 mt-1">{agent.role}</p>
              </div>
              <span className={`p-1.5 rounded ${getStatusColor(agent.status)}`}>
                {getStatusIcon(agent.status)}
              </span>
            </div>

            <div className="flex items-center gap-2 mt-3">
              <div className="flex-1 h-1.5 bg-slate-200 rounded-full overflow-hidden">
                <div
                  className={`h-full transition-all ${
                    agent.status === "completed"
                      ? "w-full bg-green-500"
                      : agent.status === "working"
                        ? "w-3/4 bg-blue-500"
                        : "w-0 bg-slate-300"
                  }`}
                ></div>
              </div>
            </div>

            {agent.lastUpdate && (
              <p className="text-xs text-slate-500 mt-2">
                {agent.lastUpdate}
              </p>
            )}
          </div>
        ))}
      </div>

      <div className="mt-6 p-4 bg-blue-50 rounded-lg border border-blue-200">
        <h4 className="font-semibold text-blue-900 text-sm mb-2">
          Evaluation Flow
        </h4>
        <div className="flex items-center gap-2 text-xs text-blue-700 overflow-x-auto">
          <span>JD Analysis</span>
          <span>→</span>
          <span>Resume Parse</span>
          <span>→</span>
          <span>Match Score</span>
          <span>→</span>
          <span>Decision</span>
          <span>→</span>
          <span>Interview Plan</span>
        </div>
      </div>
    </div>
  );
};

export default AgentOrchestratorDashboard;
