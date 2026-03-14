from .engine import PipelineEngine
from .stages.extract import ExtractStage
from .stages.validate import ValidationStage
from .stages.transform import TransformStage
from .stages.enrich import EnrichStage
from .stages.load import LoadStage

def build_pipeline():

    stages = [
        ExtractStage(),
        ValidationStage(),
        TransformStage(),
        EnrichStage(),
        LoadStage()
    ]

    return PipelineEngine(stages)