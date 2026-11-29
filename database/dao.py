from database.DB_connect import DBConnect

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO

    def get_dati_bonifico(self):
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor()
        query = """ SELECT id_filiale_origine, id_filiale_destinazione, importo 
                    FROM bonifico"""
        try:
            cursor.execute(query)
            for row in cursor:
                result.append(row)
                # non sto creando oggetto Bonifico, perchè non mi servono tutti attributi,
                # ogni elemento della lista è una riga (tuple) con origine, destinazione e importo.

        except Exception as e:
            print(f"Errore durante la query get_dati_bonifico: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    # il README richiede che il grado contenga TUTTE LE FILIALI, quindi:

    def get_filiali(self):
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor()
        query = """ SELECT id, nome, provincia 
                    FROM filiale"""
        try:
            cursor.execute(query)
            for row in cursor:
                result.append(row)
        except Exception as e:
            print(f"Errore durante la query get_filiali: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

