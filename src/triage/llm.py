"""One place to build the chat model so nodes (and tests) can swap it."""

from langchain_anthropic import ChatAnthropic

from triage import config


def get_llm() -> ChatAnthropic:
    # temperature 0: we want consistent classification, not creativity
    return ChatAnthropic(model=config.MODEL, temperature=0)
