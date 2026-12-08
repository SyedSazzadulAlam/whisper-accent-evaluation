"""Clear outputs, including embedded audio, before public release."""
from pathlib import Path
import nbformat
path = Path(__file__).resolve().parent / 'accent_whisper_evaluation.ipynb'
nb = nbformat.read(path, as_version=4)
for cell in nb.cells:
    if cell.cell_type == 'code':
        cell.outputs = []
        cell.execution_count = None
        cell.metadata.pop('execution', None)
        cell.metadata.pop('colab', None)
        cell.metadata.pop('outputId', None)
nb.metadata.pop('widgets', None)
nb.metadata.pop('colab', None)
nbformat.write(nb, path)
print(f'Cleared outputs: {path.name}')
