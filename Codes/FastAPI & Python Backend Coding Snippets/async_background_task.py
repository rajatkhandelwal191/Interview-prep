from fastapi import BackgroundTasks, FastAPI

app = FastAPI()


# Background worker function executed after the HTTP response is sent
def send_welcome_email(email: str) -> None:
    print(f"Sending welcome email to {email}...")


@app.post("/notify", status_code=202)
async def trigger_notification(email: str, background_tasks: BackgroundTasks):
    # Queue task without blocking the client response
    background_tasks.add_task(send_welcome_email, email)
    return {"status": "accepted", "detail": f"Notification queued for {email}"}
    # Time Complexity: O(1) -> Enqueuing a callable in BackgroundTasks is a constant-time list append.
    # Space Complexity: O(1) -> Stores a single task reference until execution finishes.