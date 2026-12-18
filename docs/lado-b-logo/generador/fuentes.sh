#!/usr/bin/env bash
# Baja las fuentes (licencia OFL) que usan las tres rutas a ../fonts
set -e
cd "$(dirname "$0")/.." && mkdir -p fonts && cd fonts
curl -sS -o archivoblack.ttf https://fonts.gstatic.com/s/archivoblack/v23/HTxqL289NzCGg4MzN6KJ7eW6OYs.ttf
curl -sS -o archivo62-800.ttf https://fonts.gstatic.com/s/archivo/v25/k3k6o8UDI-1M0wlSV9XAw6lQkqWY8Q-EsJaRE-NWIDdgffTTtDRp8A.ttf
curl -sS -o bricolage800.ttf https://fonts.gstatic.com/s/bricolagegrotesque/v10/3y9U6as8bTXq_nANBjzKo3IeZx8z6up5BeSl5jBNz_19PpZJMnuECpwUxJBOm_OJWiaaD30YfKfjZZoLvZvlyM0.ttf
cp "$(dirname "$0")/../../../../sistema/src/fuentes/Outfit-Medium.ttf" . 2>/dev/null || cp ../../../sistema/src/fuentes/Outfit-Medium.ttf .
