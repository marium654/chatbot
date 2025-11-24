
import chainlit as cl
import logging

from agent import agent
from agents import Runner, ToolOutputText

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

@cl.on_chat_start
async def start():
    """
    Initializes the agent and sends a static welcome message.
    """
    logging.info("Chat started. Initializing agent.")
    cl.user_session.set("agent", agent)
    await cl.Message(content="Hello, how can I assist you today?").send()

@cl.on_message
async def main(message: cl.Message):
    """
    Processes user messages, passes them to the Agent, and sends the response to the UI.
    Includes debug prints for tool outputs and enhanced logging.
    """
    logging.info(f"Received message: {message.content}")
    current_agent = cl.user_session.get("agent")  # type: Agent

    try:
        # Run the agent with the user's message
        logging.info("Running agent...")
        res = await Runner.run(current_agent, message.content)
        logging.info(f"Agent finished. Result: {res}")

        # Log tool outputs for debugging
        if res.new_items:
            for item in res.new_items:
                if isinstance(item, ToolOutputText):
                    logging.info(f"Tool used: {item.tool_name}, Args: {item.args}, Output: {item.output}")

        # Send the final response to the UI
        if res.final_output:
            logging.info(f"Sending final response to UI: {res.final_output}")
            await cl.Message(content=res.final_output).send()
        else:
            logging.warning("Agent produced no final output.")
            await cl.Message(content="Sorry, I couldn't process your request. Please try again.").send()

    except Exception as e:
        logging.error(f"An error occurred: {e}", exc_info=True)
        await cl.Message(content="An unexpected error occurred. Please check the logs for more details.").send()
