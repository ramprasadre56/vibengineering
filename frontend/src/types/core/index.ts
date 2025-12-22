import { VibengineeringAction } from "./actions";
import { VibengineeringObservation } from "./observations";
import { VibengineeringVariance } from "./variances";

/**
 * @deprecated Will be removed once we fully transition to v1 events
 */
export type VibengineeringParsedEvent =
  | VibengineeringAction
  | VibengineeringObservation
  | VibengineeringVariance;
