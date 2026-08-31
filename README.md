# Car Maintenance CLI 🚗

O aplicație interactivă scrisă în Python pentru gestionarea jurnalului de mentenanță auto direct din terminal. 
A fost dezvoltată pentru a ține o evidență clară a intervențiilor și a rulajului, stocând datele local și sigur.

## Funcționalități
* **Adăugare rapidă:** Înregistrarea kilometrajului și a tipului de intervenție (ex: regenerare DPF pentru motor 1.4 TDI, verificare presiune anvelope, revizie ulei).
* **Bază de date locală:** Folosește `sqlite3` pentru a asigura persistența datelor.
* **Securitate:** Interogările SQL sunt parametrizate pentru a preveni atacurile de tip SQL Injection.

## Tehnologii folosite
* Python 3
* SQLite
* Modulul `datetime` pentru înregistrarea automată a timpului (An-Lună-Zi Oră:Minut).# Proiect_Python