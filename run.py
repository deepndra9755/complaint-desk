
from desk import llm, loader,model
import json
from pydantic import ValidationError
import asyncio


async def main():
    correct, failed = loader.loader()
    if not correct:
        print("No valid records found")
        return
    if failed:
        print(f"Invalid records found: {len(failed)}")
    client = await llm.client_creation()
    try:
        for complaint in correct:
            response = await llm.start_chat(complaint, client)
            try:
                result = model.LLM_Response(**json.loads(response))
                print("\nClassification result:")
                print(result.model_dump())
            except (ValidationError, json.JSONDecodeError) as ve:
                print("Response validation/parsing error:", ve)

    finally:
        await client.close()


if __name__ == "__main__":
    asyncio.run(main())
