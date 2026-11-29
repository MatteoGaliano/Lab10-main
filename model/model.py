from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        # TODO

        dao = DAO()  # NOTA: creo istanza del DAO --> DAO è una classe, mentre a me serve l'oggetto concreto

        filiali = dao.get_filiali()

        self.filiali_info = {} # mi serve dizionario per associare attributi a filiale

        for id_filiale, nome, provincia in filiali:
            self.filiali_info[id_filiale] = (nome, provincia)
            self.G.add_node(id_filiale)   # aggiungo tutti i nodi

        bonifici = dao.get_dati_bonifico()

        # Aggrego importi per coppia di filiali
        collegamenti = {}

        for origine, destinazione, importo in bonifici:
            coppia = tuple(sorted((origine, destinazione)))
            # sorted serve per normalizzare la coppia, così (2,5) e (5,2) sono stesso collegamento
            # fondamentale perchè il grafo è NON ORIENTATO (il collegamento è uno solo=

            if coppia not in collegamenti:
                collegamenti[coppia] = []  # DIZIONARIO: ogni coppia ha l'importo associato

            collegamenti[coppia].append(importo)

        # Calcolo della media e inserimento degli archi
        for coppia, importi in collegamenti.items():
            media = sum(importi) / len(importi)

            if media >= threshold:
                self.G.add_edge(coppia[0], coppia[1], weight=media)

    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        # TODO

        return len(self.G.edges())

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        # TODO

        return len(self.G.nodes())

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        # TODO

        result = []

        # data = True è fondamentale per avere i pesi!!!!
        for origine, destinazione, dati in self.G.edges(data=True):
            nome_origine, provincia_origine = self.filiali_info[origine]
            nome_destinazione, provincia_destinazione = self.filiali_info[destinazione]

            result.append((
                nome_origine, provincia_origine,
                nome_destinazione, provincia_destinazione,
                dati["weight"]
            ))

        return result







