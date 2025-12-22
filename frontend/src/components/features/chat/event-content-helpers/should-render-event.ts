import { VibengineeringAction } from "#/types/core/actions";
import { VibengineeringEventType } from "#/types/core/base";
import {
  isCommandAction,
  isCommandObservation,
  isVibengineeringAction,
  isVibengineeringObservation,
} from "#/types/core/guards";
import { VibengineeringObservation } from "#/types/core/observations";

const COMMON_NO_RENDER_LIST: VibengineeringEventType[] = [
  "system",
  "agent_state_changed",
  "change_agent_state",
];

const ACTION_NO_RENDER_LIST: VibengineeringEventType[] = ["recall"];

const OBSERVATION_NO_RENDER_LIST: VibengineeringEventType[] = ["think"];

export const shouldRenderEvent = (
  event: VibengineeringAction | VibengineeringObservation,
) => {
  if (isVibengineeringAction(event)) {
    if (isCommandAction(event) && event.source === "user") {
      // For user commands, we always hide them from the chat interface
      return false;
    }

    const noRenderList = COMMON_NO_RENDER_LIST.concat(ACTION_NO_RENDER_LIST);
    return !noRenderList.includes(event.action);
  }

  if (isVibengineeringObservation(event)) {
    if (isCommandObservation(event) && event.source === "user") {
      // For user commands, we always hide them from the chat interface
      return false;
    }

    const noRenderList = COMMON_NO_RENDER_LIST.concat(
      OBSERVATION_NO_RENDER_LIST,
    );
    return !noRenderList.includes(event.observation);
  }

  return true;
};

export const hasUserEvent = (
  events: (VibengineeringAction | VibengineeringObservation)[],
) =>
  events.some((event) => isVibengineeringAction(event) && event.source === "user");
