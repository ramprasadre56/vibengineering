import { useMemo } from "react";

/**
 * Hook to check if the current domain is an All Hands SaaS environment
 * @returns True if the current domain contains "vibengineering.dev" or "vibengineering.dev" postfix
 */
export const useIsAllHandsSaaSEnvironment = (): boolean =>
  useMemo(() => {
    const { hostname } = window.location;
    return (
      hostname.endsWith("vibengineering.dev") ||
      hostname.endsWith("vibengineering.dev")
    );
  }, []);
