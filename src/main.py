from langchain_core.messages import HumanMessage
from graph import graph
from schemas import GraphStateSchema


def main():
    config = {"configurable": {"thread_id": "user1"}}

    print("Hello, what can I help you with today?")
    print("Enter any one of ('quit', 'exit', or 'end') to quit.")

    while True:
        query = input("User: \n\t")
        if query.strip().lower() in {"quit", "exit", "end"}:
            break
        initial_state = GraphStateSchema(
            messages=[
                HumanMessage(content=query),
            ]
        )

        print("AI: \n", end="\t")
        for chunk in graph.stream(
            initial_state,
            config=config,
            stream_mode="updates",
        ):
            print(chunk, end=" ")

        print("")


if __name__ == "__main__":
    main()
