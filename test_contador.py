import subprocess
import sys
from pathlib import Path
def test_contador_imprime_1_al_5():
    script = Path(__file__).parent / "Contador_palabras.py"
    resultado = subprocess.run(
        [sys.executable, str(script)],
        capture_output=True,
        text=True,
        input="1\n2\n3\n"  # opción 1, números 2 y 3 (por ejemplo)
    )
    assert resultado.returncode == 0
    salida = resultado.stdout
    for numero in range(1, 6):
        assert str(numero) in salida
