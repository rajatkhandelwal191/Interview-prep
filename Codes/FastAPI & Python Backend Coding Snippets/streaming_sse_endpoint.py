import asyncio
from fastapi import FastAPI
from fastapi.responses import StreamingResponse

app = FastAPI()


async def fake_llm_token_stream():
    # Yields tokens one by one in Server-Sent Events (SSE) format: `data: <chunk>\n\n`
    tokens = ["Hello", " from", " streaming", " LLM", " response!"]
    for token in tokens:
        yield f"data: {token}\n\n"
        await asyncio.sleep(0.2)  # Simulates token generation delay


@app.get("/stream")
async def stream_llm():
    # `StreamingResponse` sends chunks to the client immediately as they are yielded,
    # instead of waiting for the entire response to finish.
    return StreamingResponse(fake_llm_token_stream(), media_type="text/event-stream")
