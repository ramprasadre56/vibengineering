import { VibengineeringAction } from "#/types/core/actions";
import { VibengineeringObservation } from "#/types/core/observations";

export const MAX_CONTENT_LENGTH = 1000;

export const getDefaultEventContent = (
  event: VibengineeringAction | VibengineeringObservation,
): string => `\`\`\`json\n${JSON.stringify(event, null, 2)}\n\`\`\``;
