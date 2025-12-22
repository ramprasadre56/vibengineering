from typing import TYPE_CHECKING

import vibengineering.agenthub.loc_agent.function_calling as locagent_function_calling
from vibengineering.agenthub.codeact_agent import CodeActAgent
from vibengineering.core.config import AgentConfig
from vibengineering.core.logger import vibengineering_logger as logger
from vibengineering.llm.llm_registry import LLMRegistry

if TYPE_CHECKING:
    from vibengineering.events.action import Action
    from vibengineering.llm.llm import ModelResponse


class LocAgent(CodeActAgent):
    VERSION = '1.0'

    def __init__(
        self,
        config: AgentConfig,
        llm_registry: LLMRegistry,
    ) -> None:
        """Initializes a new instance of the LocAgent class.

        Parameters:
        - llm (LLM): The llm to be used by this agent
        - config (AgentConfig): The configuration for the agent
        """

        super().__init__(config, llm_registry)

        self.tools = locagent_function_calling.get_tools()
        logger.debug(
            f'TOOLS loaded for LocAgent: {", ".join([tool.get("function").get("name") for tool in self.tools])}'
        )

    def response_to_actions(self, response: 'ModelResponse') -> list['Action']:
        return locagent_function_calling.response_to_actions(
            response,
            mcp_tool_names=list(self.mcp_tools.keys()),
        )
