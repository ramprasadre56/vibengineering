import { VibengineeringParsedEvent } from ".";
import {
  UserMessageAction,
  AssistantMessageAction,
  VibengineeringAction,
  SystemMessageAction,
  CommandAction,
  FinishAction,
  TaskTrackingAction,
} from "./actions";
import {
  AgentStateChangeObservation,
  CommandObservation,
  ErrorObservation,
  MCPObservation,
  VibengineeringObservation,
  TaskTrackingObservation,
} from "./observations";
import { StatusUpdate } from "./variances";

export const isVibengineeringEvent = (
  event: unknown,
): event is VibengineeringParsedEvent =>
  typeof event === "object" &&
  event !== null &&
  "id" in event &&
  "source" in event &&
  "message" in event &&
  "timestamp" in event;

export const isVibengineeringAction = (
  event: VibengineeringParsedEvent,
): event is VibengineeringAction => "action" in event;

export const isVibengineeringObservation = (
  event: VibengineeringParsedEvent,
): event is VibengineeringObservation => "observation" in event;

export const isUserMessage = (
  event: VibengineeringParsedEvent,
): event is UserMessageAction =>
  isVibengineeringAction(event) &&
  event.source === "user" &&
  event.action === "message";

export const isAssistantMessage = (
  event: VibengineeringParsedEvent,
): event is AssistantMessageAction =>
  isVibengineeringAction(event) &&
  event.source === "agent" &&
  (event.action === "message" || event.action === "finish");

export const isErrorObservation = (
  event: VibengineeringParsedEvent,
): event is ErrorObservation =>
  isVibengineeringObservation(event) && event.observation === "error";

export const isCommandAction = (
  event: VibengineeringParsedEvent,
): event is CommandAction => isVibengineeringAction(event) && event.action === "run";

export const isAgentStateChangeObservation = (
  event: VibengineeringParsedEvent,
): event is AgentStateChangeObservation =>
  isVibengineeringObservation(event) && event.observation === "agent_state_changed";

export const isCommandObservation = (
  event: VibengineeringParsedEvent,
): event is CommandObservation =>
  isVibengineeringObservation(event) && event.observation === "run";

export const isFinishAction = (
  event: VibengineeringParsedEvent,
): event is FinishAction =>
  isVibengineeringAction(event) && event.action === "finish";

export const isSystemMessage = (
  event: VibengineeringParsedEvent,
): event is SystemMessageAction =>
  isVibengineeringAction(event) && event.action === "system";

export const isRejectObservation = (
  event: VibengineeringParsedEvent,
): event is VibengineeringObservation =>
  isVibengineeringObservation(event) && event.observation === "user_rejected";

export const isMcpObservation = (
  event: VibengineeringParsedEvent,
): event is MCPObservation =>
  isVibengineeringObservation(event) && event.observation === "mcp";

export const isTaskTrackingAction = (
  event: VibengineeringParsedEvent,
): event is TaskTrackingAction =>
  isVibengineeringAction(event) && event.action === "task_tracking";

export const isTaskTrackingObservation = (
  event: VibengineeringParsedEvent,
): event is TaskTrackingObservation =>
  isVibengineeringObservation(event) && event.observation === "task_tracking";

export const isStatusUpdate = (event: unknown): event is StatusUpdate =>
  typeof event === "object" &&
  event !== null &&
  "status_update" in event &&
  "type" in event &&
  "id" in event;

export const isActionOrObservation = (
  event: VibengineeringParsedEvent,
): event is VibengineeringAction | VibengineeringObservation =>
  isVibengineeringAction(event) || isVibengineeringObservation(event);
