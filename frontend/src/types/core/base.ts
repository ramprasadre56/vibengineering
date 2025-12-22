export type VibengineeringEventType =
  | "message"
  | "system"
  | "agent_state_changed"
  | "change_agent_state"
  | "run"
  | "read"
  | "write"
  | "edit"
  | "run_ipython"
  | "delegate"
  | "browse"
  | "browse_interactive"
  | "reject"
  | "think"
  | "finish"
  | "error"
  | "recall"
  | "mcp"
  | "call_tool_mcp"
  | "task_tracking"
  | "user_rejected";

export type VibengineeringSourceType = "agent" | "user" | "environment";

interface VibengineeringBaseEvent {
  id: number;
  source: VibengineeringSourceType;
  message: string;
  timestamp: string; // ISO 8601
}

export interface VibengineeringActionEvent<
  T extends VibengineeringEventType,
> extends VibengineeringBaseEvent {
  action: T;
  args: Record<string, unknown>;
}

export interface VibengineeringObservationEvent<
  T extends VibengineeringEventType,
> extends VibengineeringBaseEvent {
  cause: number;
  observation: T;
  content: string;
  extras: Record<string, unknown>;
}
