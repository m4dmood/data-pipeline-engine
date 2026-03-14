class PipelineEngine:

    def __init__(self, stages):
        self.stages = stages

    async def run(self, data):
        current = data
        for s in self.stages:
            current = await s.process(current)
        return current
