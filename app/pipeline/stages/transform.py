class TransformStage:
    def process(self, data):

        data["machine_id"] = data["machine_id"].upper()

        return data