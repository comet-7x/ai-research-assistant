import asyncio
import sys

from agents import Runner
from openai.types.responses import ResponseTextDeltaEvent

from .agents import orchestrator_agent


async def run(question: str) -> None:
    print(f"\nResearching: {question}\n")
    print("=" * 60)

    result = Runner.run_streamed(orchestrator_agent, input=question)
    async for event in result.stream_events():
        if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
            print(event.data.delta, end="", flush=True)

    print("\n" + "=" * 60)
    print("Done.")


def main() -> None:
    if len(sys.argv) < 2:
        print('Usage: research "your question here"')
        print('Example: research "Compare PostgreSQL vs MongoDB for high-concurrency writes"')
        sys.exit(1)

    question = " ".join(sys.argv[1:])
    asyncio.run(run(question))


if __name__ == "__main__":
    main()
