class LoadStage:
    async def process(self, data):

        print("Saving record:", data)

        return data