"""Model implementations for Sepsis Sentinel.

Submodules are intentionally not imported eagerly here. Some model families have
optional heavy dependencies, such as PyTorch Geometric for the heterogeneous GNN,
and importing them at package import time breaks lightweight CI jobs that only
exercise TFT and fusion components.
"""

__all__ = [
    "TFTEncoder",
    "HeteroGNN",
    "MedicalHeteroGATConv",
    "FusionHead",
    "FocalLoss",
    "AttentionFusion",
]


def __getattr__(name):
    if name == "TFTEncoder":
        from .tft_encoder import TFTEncoder

        return TFTEncoder
    if name in {"HeteroGNN", "MedicalHeteroGATConv"}:
        from .hetero_gnn import HeteroGNN, MedicalHeteroGATConv

        return {"HeteroGNN": HeteroGNN, "MedicalHeteroGATConv": MedicalHeteroGATConv}[name]
    if name in {"FusionHead", "FocalLoss", "AttentionFusion"}:
        from .fusion_head import AttentionFusion, FocalLoss, FusionHead

        return {
            "FusionHead": FusionHead,
            "FocalLoss": FocalLoss,
            "AttentionFusion": AttentionFusion,
        }[name]
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
