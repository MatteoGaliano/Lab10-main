import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        # TODO

        # VERIFICO SOGLIA
        try:
            threshold = float(self._view.importo_medio_minimo.value)
            # converto in float la condizione recuperata dal TextField della View

        except ValueError: # gestisco caso in cui testo non sia convertibile
            self._view.show_alert("Inserire un importo numerico valido.")
            return

        self._model.costruisci_grafo(threshold)
        # costruisco grafico FILTRATO

        num_filiali = self._model.get_num_nodes()
        num_collegamenti = self._model.get_num_edges()
        collegamenti = self._model.get_all_edges()

        self._view.lista_visualizzazione.controls.clear()
        # rimuovo risultati precedenti!!! RICORDA

        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di filiali: {num_filiali}")
        )

        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di collegamenti: {num_collegamenti}")
        )

        for i, (nome_origine, provincia_origine,
                nome_destinazione, provincia_destinazione, peso) in enumerate(collegamenti, 1):
            testo = (
                f"{i}) [Filiale di {nome_origine} ({provincia_origine}) -> "
                f"Filiale di {nome_destinazione} ({provincia_destinazione})] -- "
                f"Importo medio per bonifico: euro {peso:.2f}"
            )

            # enumerate(x,y) ottiene x (elemento della lista corrente = collegamento) e y numero progressivo i

            self._view.lista_visualizzazione.controls.append(ft.Text(testo))

        self._view.update()  # RICORDA UPDATE

