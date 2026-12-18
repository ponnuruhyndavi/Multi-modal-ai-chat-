
import asyncio


async def generate_chunks():

    chunks = ["Hello ", "how are ", "you?"]

    for chunk in chunks:
        await asyncio.sleep(0.1)
        yield chunk


async def interrupted_chunks():

    yield "First part "
    yield "Second part "

    raise RuntimeError("Connection interrupted")


async def collect_stream(source=None):

    if source is None:
        source = generate_chunks()

    result = ""

    try:

        async for chunk in source:
            result += chunk

        return {
            "status": "success",
            "text": result
        }

    except Exception as error:

        return {
            "status": "interrupted",
            "text": result,
            "error": str(error)
        }


if __name__ == "__main__":

    async def main():

        result = await collect_stream()
        print("Normal:", result)

        result = await collect_stream(interrupted_chunks())
        print("Interrupted:", result)

    asyncio.run(main())
