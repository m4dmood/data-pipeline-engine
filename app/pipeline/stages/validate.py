class ValidationStage:
    def process(self, data):
        errors = []

        if "machine_id" not in data:
            errors.append("missing_machine_id")

        if errors:
            return {
                "errors": errors,
                "raw": data
            }
        
        return data