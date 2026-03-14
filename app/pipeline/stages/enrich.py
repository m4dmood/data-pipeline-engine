class EnrichStage:
    def process(self, data):
        data["plant"] = "factory_alpha"

        return data