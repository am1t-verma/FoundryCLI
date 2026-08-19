from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parent.parent))

from phase5.bedrock_client import ask
from tool_selection import has_tool_call
from tool_call_parser import parse_tool_calls
from phase7.token_counter import count_messages_tokens
from phase7.messages_trimmer import trim_messages
from phase7.summarizer import summarize_messages

class Agent:

    def __init__(self, state, registry, executor, long_term_memory = None):
        self.state = state
        self.registry = registry
        self.executor = executor
        self.long_term_memory = long_term_memory
        self.max_context_messages = 10
        self.max_context_tokens = 50
        self.max_history_messages = 6
        self.summary_trigger_messages = 8

    def run(self, user_message):

        print("Short-term memory :", self.state.short_term_memory)
        self.state.messages.append(
            {
                "role" : "user",
                "content" : [{
                    "text" : user_message
                }]
            }
        )
        token_count = count_messages_tokens(self.state.messages)
        print("Estimated tokens :", token_count)

        if token_count > self.max_context_tokens:
            print("Token context limit reached !")
        max_iterations = 5
        for iteration in range(max_iterations):

            print(f"Agent Iteration {iteration + 1}")
            print("Agent is thinking ...")

            # Get all available tool definitions
            tools = self.registry.get_tool_definitions()

            # Ask Bedrock
            if len(self.state.messages) > self.summary_trigger_messages:
                summary = summarize_messages(self.state.messages)

                recent_messages = trim_messages(
                    self.state.messages,
                    self.max_history_messages
                )

                self.state.messages = [
                    {
                        "role" : "user",
                        "content" : [
                            {
                                "text" : f"Conversation summary :{summary}"
                            }
                        ]
                    }
                ] + recent_messages

            memory_context = ""
            if self.state.short_term_memory:
                memory_context = (
                    "short-term memory:\n"
                    f"{self.state.short_term_memory}"
                )

            long_term_context = ""
            if self.long_term_memory:
                stored_memory = self.long_term_memory.load()

                if stored_memory:
                    long_term_context = (
                        "Long-term memory:\n"
                        f"{stored_memory}"
                    )
            context_messages = list(self.state.messages)
            memory_blocks = []
            if memory_context:
                memory_blocks.append(
                    {
                        "text" : memory_context
                    }
                )
            if long_term_context:
                memory_blocks.append(
                    {
                        "text" : long_term_context
                    }
                )

            if memory_blocks:
                context_messages.insert(
                    0,
                    {
                        "role" : "user",
                        "content" : memory_blocks
                    }
                )

            # if memory_context:
            #     context_messages.insert(
            #         0,
            #             {
            #                 "role" : "user",
            #                 "content" : [{
            #                 "text" : memory_context
            #             }
            #         ]
            #     }
            # )
                
            response_data = ask(
                context_messages,
                tools
            )

            response = response_data["message"]
            usage = response_data["usage"]

            print("Input tokens :", usage["inputTokens"])
            print("Output tokens :", usage["outputTokens"])
            print("Total tokens:", usage["totalTokens"])

            # Save assistant response
            self.state.messages.append(response)

            # Check for tool calls
            if has_tool_call(response):

                print("tool call detected")

                # Parse ALL tool calls
                tool_calls = parse_tool_calls(response)

                # Store results for all tools
                tool_results = []

                for tool_call in tool_calls:

                    result = self.executor.execute(
                        tool_call
                    )

                    print("RESULT :", result)
                    print("SUCCESS :", result.success)
                    print("DATA :", result.data)
                    print("ERROR:", result.error)

                    if result.success:
                        result_text = str(result.data)

                    else:
                        result_text = f"Tool failed : {result.error}"

                    tool_results.append(
                        {
                            "toolResult" : {
                                "toolUseId" : tool_call.tool_use_id,
                                "content" : [
                                    {
                                        "text" : result_text
                                    }
                                ]
                            }
                        }
                    )

                # Send ALL tool results as ONE message
                self.state.messages.append(
                    {
                        "role": "user",
                        "content": tool_results
                    }
                )

                # Ask Bedrock again
                continue

            # No tool call → final answer
            final_text = ""

            for content in response["content"]:

                if "text" in content:
                    final_text += content["text"]

            self.state.status = "Completed"
            self.state.current_step = "Task Completed"

            print(final_text)
            return final_text

        self.state.status = "Failed"
        self.state.current_step = "Max Iteration reached"
        print("Maximum iterations reached")