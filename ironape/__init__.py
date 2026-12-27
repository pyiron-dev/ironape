import importlib.metadata

try:
    # Installed package will find its version
    __version__ = importlib.metadata.version(__name__)
except importlib.metadata.PackageNotFoundError:
    # Repository clones will register an unknown version
    __version__ = "0.0.0+unknown"


from ironape.converter import knowledge_graph_to_ape
from ironape.run import run_ape

__all__ = ["knowledge_graph_to_ape", "run_ape"]
