from app.pipeline.pipeline import build_pipeline
from fastapi import router


@router.post("/ingest")
async def ingest(data: dict):
    pipeline = build_pipeline()
    result = await pipeline.run(data)
    return {"status": "success", "result": result}