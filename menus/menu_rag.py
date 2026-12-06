from rag.SinRag import SinRag
from rag.cargar_documento import CargarDocumento
from rag.dividir_chunks import DividirChunks
from rag.embeddings import ComparadorEmbeddings
from rag.buscar import Buscar
from rag.ragcompleto import ModeloRAG
class MenuRag(object):
    def __init__(self, rag):
        self.rag = rag

    def display(self):
        print("RAG Menu: ")
        print("1. Modelo sin conocimeniento de tus documentos")
        print("2. Cargar Documentos")
        print("3. Dividir Documentos en Fragmentos o Chunks")
        print("4. Embeddings: convertir texto en números")
        print("5. Almacén vectorial y búsqueda semántica")
        print("6. RAG completo: recuperar + generar")
        print("0. Salir")

    def handle_choice(self, choice):
        if choice == "1":
            sin_rag = SinRag()
            pregunta = ""
            respuesta = sin_rag.preguntar(pregunta)
            print(respuesta)
        elif choice == "2":
            cargar_doc = CargarDocumento()
            cargar_doc.cargar()
        elif choice == "3":
            dividir_chunks = DividirChunks()
            dividir_chunks.dividir()
        elif choice == "4":
            comparador = ComparadorEmbeddings()
            comparador.comparar()
        elif choice == "5":
            buscar = Buscar()
            buscar.buscar()
        elif choice == "6":
            rag_completo = ModeloRAG()
            rag_completo.generar_respuesta()
        elif choice == "0":
            print("Saliendo del menú.")
        else:
            print("Opción no válida. Por favor, elige una opción del 0 al 6.")
