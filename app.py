import os
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    # 1. Odbieramy dane wysłane z formularza przez metodę GET
    liczba = request.args.get('liczba', '').strip().upper()
    system_z = request.args.get('system_z', '10')
    system_na = request.args.get('system_na', '2')

    wynik = None
    blad = None

    # 2. Jeśli pole 'liczba' nie jest puste, zaczynamy liczenie
    if liczba:
        try:
            podstawa_z = int(system_z)
            podstawa_na = int(system_na)

            # Walidacja: int() rzuci błąd, jeśli znaki nie pasują do systemu
            dziesietnie = int(liczba, podstawa_z)

            # Zabezpieczenie: limit wielkości liczby (wymóg profesora)
            if dziesietnie > 1000000:
                raise ValueError("Liczba jest zbyt duża.")

            # 3. Konwersja na system docelowy
            if podstawa_na == 10:
                wynik = str(dziesietnie)
            elif podstawa_na == 2:
                wynik = bin(dziesietnie)[2:]
            elif podstawa_na == 16:
                wynik = hex(dziesietnie)[2:].upper()

        except ValueError:
            # Tutaj lądujemy, jeśli walidacja nie przejdzie
            blad = f"Błąd: '{liczba}' to niepoprawna wartość dla wybranego systemu."

    # 4. Renderowanie (SSR) - wysyłamy dane do pliku HTML
    return render_template('index.html', liczba=liczba, system_z=system_z,
                           system_na=system_na, wynik=wynik, blad=blad)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
