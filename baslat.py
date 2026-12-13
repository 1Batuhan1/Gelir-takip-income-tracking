"""PyInstaller giriş noktası: GelirTakip.exe bu dosyadan derlenir.

Paket içindeki göreli içe aktarmalar (`from .db import ...`) doğrudan
`gelir_takip/__main__.py` derlenirse çalışmaz; bu yüzden paketi buradan çağırıyoruz.
Derleme:  python -m PyInstaller --onefile --windowed --name GelirTakip baslat.py
"""

from gelir_takip.__main__ import main

if __name__ == "__main__":
    raise SystemExit(main())
