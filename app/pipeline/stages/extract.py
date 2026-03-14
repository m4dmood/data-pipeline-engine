class ExtractStage:
    def __init__(self, name: str):
        self.name = name

    async def process(self, data):
        # Placeholder for the actual extraction logic
        print(f"Executing {self.name} stage with data: {data}")
        return data  # In a real implementation, this would return the extracted data