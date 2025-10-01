import threading 
import random    
import time      

class FilosofoJantar(threading.Thread):  
    contagem_refeicoes = []           
    tempo_comendo_ms = []            
    semafaro_mesa = threading.Semaphore(2) 
   
    nomes_filosofos = [
        "Filósofo 1",
        "Filósofo 2",
        "Filósofo 3",
        "Filósofo 4",
        "Filósofo 5"
    ]

    def __init__(self, indice: int, garfo_esquerdo: threading.Lock, garfo_direito: threading.Lock):
        super().__init__() 
        self.indice = indice  
        self.garfo_esquerdo = garfo_esquerdo  
        self.garfo_direito = garfo_direito   
        self.random = random.Random()        
        self.em_loop = True                   
        self.nome = self.nomes_filosofos[indice]  

    def run(self):
        while self.em_loop:  
            print(f"[{self.nome}] Pensando...")  
            time.sleep(self.random.randint(0, 1)) 

            FilosofoJantar.semafaro_mesa.acquire()  
            try:
            
                esquerda = self.garfo_esquerdo.acquire(timeout=0.01)
                if esquerda:
                    print(f"[{self.nome}] Pegou o garfo esquerdo")
                else:
                    print(f"[{self.nome}] Falha ao pegar o garfo esquerdo")

                direita = self.garfo_direito.acquire(timeout=0.01)
                if direita:
                    print(f"[{self.nome}] Pegou o garfo direito")
                else:
                    print(f"[{self.nome}] Falha ao pegar o garfo direito")
                
                if esquerda and direita:
                    print(f"[{self.nome}] Tem os dois garfos, começando a comer")
                    t0 = time.perf_counter() 
                    time.sleep(self.random.uniform(0, 1)) 
                    duracao = (time.perf_counter() - t0) * 1000 

                    FilosofoJantar.contagem_refeicoes[self.indice] += 1     
                    FilosofoJantar.tempo_comendo_ms[self.indice] += duracao  

                    print(f"[{self.nome}] Terminou de comer ({duracao:.2f} ms)")

                    self.garfo_direito.release()
                    self.garfo_esquerdo.release()

                else:
                    if esquerda and not direita:
                        print(f"[{self.nome}] Só ficou com o garfo esquerdo — largando e voltando a pensar")
                        self.garfo_esquerdo.release()
                    elif direita and not esquerda:
                        print(f"[{self.nome}] Só ficou com o garfo direito — largando e voltando a pensar")
                        self.garfo_direito.release()
                    else:
                        print(f"[{self.nome}] Não conseguiu nenhum garfo — voltando a pensar")
            finally:
                FilosofoJantar.semafaro_mesa.release()  
  
    def parar(self):
        self.em_loop = False 

def simular_jantar(duracao_segundos: float = 10):
    N = 5  
   
    FilosofoJantar.contagem_refeicoes = [0] * N
    FilosofoJantar.tempo_comendo_ms = [0.0] * N
   
    garfos = [threading.Lock() for _ in range(N)]
    
    filosofos = [FilosofoJantar(i, garfos[i], garfos[(i + 1) % N]) for i in range(N)]
    
    print("\n" + "=" * 50)
    print(" INÍCIO DA SIMULAÇÃO DO JANTAR DOS FILÓSOFOS ".center(50, "="))
    print("=" * 50 + "\n")

    t_inicio = time.perf_counter()  
    for f in filosofos:
        f.start()  

    time.sleep(duracao_segundos)  

    for f in filosofos:
        f.parar() 
    for f in filosofos:
        f.join()  

    duracao_total = time.perf_counter() - t_inicio  

    print("\n" + "-" * 50)
    print(f"Tempo total de execução: {duracao_total:.2f} segundos")
    print("Estatísticas por filósofo:")
    print(f"{'Filósofo':<12} {'Refeições':<10} {'Tempo (ms)':<12}")
    print("-" * 50)
    for i in range(N):
        r = FilosofoJantar.contagem_refeicoes[i]
        tm = FilosofoJantar.tempo_comendo_ms[i]
        print(f"{FilosofoJantar.nomes_filosofos[i]:<12} {r:<10} {tm:<12.2f}")
    print("-" * 50)

if __name__ == "__main__":
    simular_jantar(duracao_segundos=10)