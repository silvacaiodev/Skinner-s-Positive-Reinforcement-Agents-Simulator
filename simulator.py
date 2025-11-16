import tkinter as tk
from tkinter import messagebox
import random

# ==============================================================================
#  PARTE 1: ESTRATÉGIAS DOS AGENTES (Cérebros)
# ==============================================================================

def agente_aleatorio(memoria):
	"""Agente que não aprende e sempre escolhe aleatoriamente."""
	return random.choice(['Executar', 'Não Executar'])

def agente_aprendiz_reforco_positivo(memoria):
	"""Agente 'Equilibrado'. Decide com base nos pesos."""
	if 'pesos' not in memoria: memoria['pesos'] = {'Executar': 50, 'Não Executar': 50}
	pesos = memoria['pesos']
	return random.choices(list(pesos.keys()), weights=list(pesos.values()), k=1)[0]

def agente_teimoso_resiliente(memoria):
	"""Agente 'Teimoso'. Decide com base nos pesos (que começarão altos)."""
	if 'pesos' not in memoria: memoria['pesos'] = {'Executar': 90, 'Não Executar': 10}
	pesos = memoria['pesos']
	return random.choices(list(pesos.keys()), weights=list(pesos.values()), k=1)[0]

def agente_supersticioso_sugestionavel(memoria):
	"""Agente 'Supersticioso'. Decide com base nos pesos."""
	if 'pesos' not in memoria: memoria['pesos'] = {'Executar': 50, 'Não Executar': 50}
	pesos = memoria['pesos']
	return random.choices(list(pesos.keys()), weights=list(pesos.values()), k=1)[0]

def agente_surto_de_extincao(memoria):
	"""Agente 'Surto de Extinção'. Decide com base nos pesos (que começarão altos)."""
	if 'pesos' not in memoria: memoria['pesos'] = {'Executar': 80, 'Não Executar': 20}
	pesos = memoria['pesos']
	return random.choices(list(pesos.keys()), weights=list(pesos.values()), k=1)[0]

# ==============================================================================
#  PARTE 2: SIMULADOR MANUAL (Para Interação Humana)
# ==============================================================================

class SimuladorManual:
	def __init__(self, root, modo_reforco):
		self.root = root; self.modo_reforco = modo_reforco; self.score = 0
		self.pending_feedback_message = None; self.pending_feedback_color = "black"; self.pending_score_change = 0
		self.score_visible = tk.BooleanVar(value=True)
		self.root.title(f"Modo Manual - Reforço: {self.modo_reforco.upper()}"); self.root.geometry("400x400")
		self.root.protocol("WM_DELETE_WINDOW", self.fechar_janela)
		self.criar_widgets(); self.proxima_rodada() 
	def criar_widgets(self):
		self.label_instrucao = tk.Label(self.root, text="", font=("Arial", 12, "bold")); self.label_instrucao.pack(pady=10)
		self.frame_botoes = tk.Frame(self.root); self.frame_botoes.pack(pady=20)
		self.botao_executar = tk.Button(self.frame_botoes, text="Executar Ação", width=15, command=lambda: self.verificar_clique('Executar'), state="disabled"); self.botao_executar.grid(row=0, column=0, padx=10)
		self.botao_nao_executar = tk.Button(self.frame_botoes, text="Não Executar Ação", width=15, command=lambda: self.verificar_clique('Não Executar'), state="disabled"); self.botao_nao_executar.grid(row=0, column=1, padx=10)
		self.label_feedback = tk.Label(self.root, text="", font=("Arial", 14, "bold")); self.label_feedback.pack(pady=10)
		self.label_score = tk.Label(self.root, text=f"Pontos: {self.score}", font=("Arial", 12)); self.label_score.pack(pady=10)
		self.toggle_score = tk.Checkbutton(self.root, text="Exibir Pontuação", variable=self.score_visible, onvalue=True, offvalue=False, command=self.atualizar_visibilidade_score); self.toggle_score.pack(pady=5)
		self.botao_encerrar = tk.Button(self.root, text="Encerrar Simulação", command=self.fechar_janela, bg="#FFDDDD"); self.botao_encerrar.pack(pady=15)
	def atualizar_visibilidade_score(self):
		if self.score_visible.get(): self.label_score.config(text=f"Pontos: {self.score}")
		else: self.label_score.config(text="")
	def verificar_clique(self, botao_clicado):
		self.botao_executar.config(state="disabled"); self.botao_nao_executar.config(state="disabled"); self.label_instrucao.config(text="")
		if self.pending_feedback_message:
			self.label_feedback.config(text=self.pending_feedback_message, fg=self.pending_feedback_color); self.score += self.pending_score_change
			self.atualizar_visibilidade_score(); self.pending_feedback_message = None 
		else: self.label_feedback.config(text="")
		if botao_clicado == 'Executar': self.aplicar_reforco(sucesso=True)
		else: self.aplicar_reforco(sucesso=False)
	def proxima_rodada(self):
		if self.modo_reforco != 'atrasado': self.label_feedback.config(text="")
		self.label_instrucao.config(text="Estímulo Apresentado!", fg="blue"); self.botao_executar.config(state="normal"); self.botao_nao_executar.config(state="normal")
	def aplicar_reforco(self, sucesso):
		if sucesso: current_message = "Ação Executada! +10"; current_color = "green"; current_score_change = 10
		else: current_message = "Omissão!"; current_color = "red"; current_score_change = -5
		if self.modo_reforco == 'imediato':
			self.label_feedback.config(text=current_message, fg=current_color); self.score += current_score_change
			self.atualizar_visibilidade_score(); self.root.after(1500, self.proxima_rodada)
		elif self.modo_reforco == 'atrasado':
			self.pending_feedback_message = current_message; self.pending_feedback_color = current_color; self.pending_score_change = current_score_change
			self.root.after(1500, self.proxima_rodada)
		elif self.modo_reforco == 'ausente':
			self.label_feedback.config(text=""); self.score += current_score_change
			self.atualizar_visibilidade_score(); self.root.after(1000, self.proxima_rodada)
	def fechar_janela(self): self.root.destroy()

# ==============================================================================
#  PARTE 3: NÚCLEO DA SIMULAÇÃO
# ==============================================================================

class SimuladorAutomatico(tk.Frame):
	def __init__(self, root, modo_reforco, agente_strategy_func, max_rodadas, delay_ms, agente_desc, on_complete_callback):
		super().__init__(root); self.pack(fill="both", expand=True)
		self.modo_reforco = modo_reforco; self.agente_strategy = agente_strategy_func; self.max_rodadas = max_rodadas
		self.delay_ms = delay_ms; self.agente_desc = agente_desc; self.on_complete_callback = on_complete_callback
		self.score = 0; self.rodada_atual = 0; self.agente_memoria = {} 
		self.criar_widgets(); self.iniciar_simulacao()
	def criar_widgets(self):
		bottom_frame = tk.Frame(self, bg="#F0F0F0", relief="sunken", bd=1); bottom_frame.pack(side="bottom", fill="x", ipady=5)
		velocidade_txt = f"Velocidade: {self.delay_ms}ms/rodada"; info_txt = f"Modo: {self.modo_reforco.upper()} | {velocidade_txt}"
		self.label_info = tk.Label(bottom_frame, text=info_txt, font=("Arial", 9, "italic"), bg="#F0F0F0"); self.label_info.pack(pady=(5,0))
		self.label_agente_desc = tk.Label(bottom_frame, text=f"Lógica do Agente: {self.agente_desc}", font=("Arial", 9), bg="#F0F0F0"); self.label_agente_desc.pack(pady=(0,5))
		score_frame = tk.Frame(self); score_frame.pack(pady=(20, 10))
		self.label_score = tk.Label(score_frame, text=f"Pontos: 0 | Rodada: 0/{self.max_rodadas}", font=("Arial", 18, "bold")); self.label_score.pack(side="left")
		self.pulse_indicator = tk.Label(score_frame, text="●", fg="lightgrey", font=("Arial", 16)); self.pulse_indicator.pack(side="left", padx=10)
		self.frame_botoes = tk.Frame(self); self.frame_botoes.pack(pady=20)
		self.botoes_visuais = {
			'Executar': tk.Button(self.frame_botoes, text="Executar Ação", state="disabled", width=15),
			'Não Executar': tk.Button(self.frame_botoes, text="Não Executar Ação", state="disabled", width=15)
		}
		self.botoes_visuais['Executar'].grid(row=0, column=0, padx=10); self.botoes_visuais['Não Executar'].grid(row=0, column=1, padx=10)
		self.label_feedback = tk.Label(self, text="", font=("Arial", 14, "bold")); self.label_feedback.pack(pady=10)
	def iniciar_simulacao(self): self.proxima_rodada(); self.executar_rodada()
	def executar_rodada(self):
		self.pulse_indicator.config(fg="red"); self.after(50, lambda: self.pulse_indicator.config(fg="lightgrey"))
		if self.rodada_atual >= self.max_rodadas: self.finalizar_simulacao(); return
		self.rodada_atual += 1; acao_agente = self.agente_strategy(self.agente_memoria); self.visualizar_escolha(acao_agente)
		if acao_agente == 'Executar': self.score += 10; self.atualizar_memoria_agente(acao_agente, sucesso=True); self.aplicar_reforco()
		else: self.score -= 5; self.label_feedback.config(text="Omissão!", fg="red"); self.atualizar_memoria_agente(acao_agente, sucesso=False)
		self.label_score.config(text=f"Pontos: {self.score} | Rodada: {self.rodada_atual}/{self.max_rodadas}")
		self.proxima_rodada(); self.after(self.delay_ms, self.executar_rodada)
	def finalizar_simulacao(self):
		self.pulse_indicator.config(fg="green"); self.label_feedback.config(text="Simulação Concluída!", fg="blue")
		self.on_complete_callback(self.modo_reforco, self.score)
	def proxima_rodada(self): print(f"Rodada {self.rodada_atual + 1}: Estímulo. Memória: {self.agente_memoria}")
	def aplicar_reforco(self):
		if self.modo_reforco == 'imediato': self.mostrar_feedback("Ação Executada! +10")
		elif self.modo_reforco == 'atrasado': self.after(int(self.delay_ms * 0.75), lambda: self.mostrar_feedback("Ação Executada! +10"))
	def mostrar_feedback(self, msg): self.label_feedback.config(text=msg, fg="green")
	def visualizar_escolha(self, acao):
		outra_acao = 'Não Executar' if acao == 'Executar' else 'Executar'
		self.botoes_visuais[acao].config(relief="sunken", bg="lightblue"); self.botoes_visuais[outra_acao].config(relief="raised", bg="SystemButtonFace")
	def atualizar_memoria_agente(self, acao_realizada, sucesso):
		taxa_padrao = 5
		if self.agente_strategy == agente_aprendiz_reforco_positivo:
			pesos = self.agente_memoria.setdefault('pesos', {'Executar': 50, 'Não Executar': 50})
			outra_acao = 'Não Executar' if acao_realizada == 'Executar' else 'Executar'
			if sucesso: pesos[acao_realizada] += taxa_padrao; pesos[outra_acao] -= taxa_padrao
			else: pesos[acao_realizada] -= taxa_padrao; pesos[outra_acao] += taxa_padrao
		elif self.agente_strategy == agente_teimoso_resiliente:
			pesos = self.agente_memoria.setdefault('pesos', {'Executar': 90, 'Não Executar': 10})
			outra_acao = 'Não Executar' if acao_realizada == 'Executar' else 'Executar'; taxa_lenta = 1
			if sucesso: pesos[acao_realizada] += taxa_lenta
			else: pesos[acao_realizada] -= taxa_lenta; pesos[outra_acao] += taxa_lenta
		elif self.agente_strategy == agente_supersticioso_sugestionavel:
			pesos = self.agente_memoria.setdefault('pesos', {'Executar': 50, 'Não Executar': 50})
			outra_acao = 'Não Executar' if acao_realizada == 'Executar' else 'Executar'
			if random.random() < 0.25: sucesso = not sucesso
			if sucesso: pesos[acao_realizada] += taxa_padrao; pesos[outra_acao] -= taxa_padrao
			else: pesos[acao_realizada] -= taxa_padrao; pesos[outra_acao] += taxa_padrao
		elif self.agente_strategy == agente_surto_de_extincao:
			pesos = self.agente_memoria.setdefault('pesos', {'Executar': 80, 'Não Executar': 20})
			frustracao = self.agente_memoria.setdefault('frustracao', 0)
			outra_acao = 'Não Executar' if acao_realizada == 'Executar' else 'Executar'
			if sucesso:
				self.agente_memoria['frustracao'] = 0; pesos[acao_realizada] += taxa_padrao; pesos[outra_acao] -= taxa_padrao
			else:
				frustracao += 1; self.agente_memoria['frustracao'] = frustracao
				if frustracao < 5: pesos[acao_realizada] += taxa_padrao * 2; pesos[outra_acao] -= taxa_padrao * 2
				else: pesos[acao_realizada] -= taxa_padrao; pesos[outra_acao] += taxa_padrao
		if 'pesos' in self.agente_memoria:
			self.agente_memoria['pesos']['Executar'] = max(1, self.agente_memoria['pesos']['Executar'])
			self.agente_memoria['pesos']['Não Executar'] = max(1, self.agente_memoria['pesos']['Não Executar'])

# ==============================================================================
#  PARTE 4: GERENCIADOR DO EXPERIMENTO
# ==============================================================================

class GerenciadorDeExperimento:
	"""
	ATUALIZADO:
	'exibir_ranking_final' agora cria um Frame de resultados
	dentro do 'container_frame', em vez de um messagebox.
	"""
	def __init__(self, root, agente_strategy, agente_desc, max_rodadas, delay_ms):
		self.main_root = root
		self.agente_strategy = agente_strategy
		self.agente_desc = agente_desc 
		self.max_rodadas = max_rodadas
		self.delay_ms = delay_ms
		self.modos_a_testar = ['imediato', 'atrasado', 'ausente']
		self.resultados = {}
		self.current_sim_frame = None 

		self.main_root.title("Gerenciador de Experimento")
		self.main_root.geometry("550x450")

		self.agente_nome = self.get_agente_nome(agente_strategy)

		self.label_status = tk.Label(self.main_root, text=f"Testando o agente:\n'{self.agente_nome}'", font=("Arial", 12))
		self.label_status.pack(pady=10)

		self.container_frame = tk.Frame(self.main_root)
		self.container_frame.pack(fill="both", expand=True, padx=10, pady=10)

		self.iniciar_proxima_simulacao()

	def get_agente_nome(self, strategy_func):
		
		for nome, (func, desc) in agentes_disponiveis_map.items():
			if func == strategy_func:
				return nome
		return "Desconhecido"

	def iniciar_proxima_simulacao(self):
		if self.current_sim_frame:
			self.current_sim_frame.destroy()

		if self.modos_a_testar:
			modo_atual = self.modos_a_testar.pop(0)
			self.label_status.config(text=f"Executando simulação para:\n{modo_atual.upper()}")

			self.current_sim_frame = SimuladorAutomatico(
				root=self.container_frame,
				modo_reforco=modo_atual,
				agente_strategy_func=self.agente_strategy,
				max_rodadas=self.max_rodadas,
				delay_ms=self.delay_ms,
				agente_desc=self.agente_desc,
				on_complete_callback=self.coletar_resultado
			)
		else:
			self.exibir_ranking_final() 

	def coletar_resultado(self, modo, score):
		self.resultados[modo] = score
		self.main_root.after(1000, self.iniciar_proxima_simulacao)

	
	def exibir_ranking_final(self):
		"""
		Substitui o 'messagebox' por um Frame de resultados
		dentro da própria janela.
		"""
		
		if self.current_sim_frame:
			self.current_sim_frame.destroy()

		self.label_status.config(text="Experimento concluído!")

		ranking_ordenado = sorted(self.resultados.items(), key=lambda item: item[1], reverse=True)

		results_frame = tk.Frame(self.container_frame, pady=15)
		results_frame.pack(fill="both", expand=True)

		title_label = tk.Label(results_frame, text=f"Ranking Final para:\n{self.agente_nome}", 
			font=("Arial", 16, "bold"))
		title_label.pack(pady=(10, 20))

		ranking_frame = tk.Frame(results_frame)
		ranking_frame.pack()

		for i, (modo, score) in enumerate(ranking_ordenado):
			cor = "green" if i == 0 else "black"
			result_text = f"{i+1}º Lugar: Reforço {modo.upper()} -> {score} pontos"
			result_label = tk.Label(ranking_frame, text=result_text, 
				font=("Arial", 12), fg=cor)
			result_label.pack(anchor="w", pady=5)

		close_button = tk.Button(results_frame, text="Fechar Experimento", 
			command=self.main_root.destroy, 
			bg="#FFDDDD", font=("Arial", 10, "bold"))
		close_button.pack(pady=40)

# ==============================================================================
#  PARTE 5: JANELA DE SELEÇÃO
# ==============================================================================

# Mapa global de agentes com tuplas (função, descrição)
agentes_disponiveis_map = {
	"Agente Aprendiz (Equilibrado)": (
		agente_aprendiz_reforco_positivo, 
		"Aprende com reforço, ajustando pesos."
	),
	"Agente Teimoso (Resiliente)": (
		agente_teimoso_resiliente,
		"Começa treinado e resiste à extinção (aprende devagar)."
	),
	"Agente Supersticioso (Sugestionável)": (
		agente_supersticioso_sugestionavel,
		"Tem 25% de chance de aprender a lição errada."
	),
	"Agente Surto de Extinção (Frustrado)": (
		agente_surto_de_extincao,
		"Tenta mais forte nas primeiras falhas, depois desiste."
	),
	"Agente Aleatório (Controle)": (
		agente_aleatorio,
		"Não aprende. Escolhe aleatoriamente (Controle)."
	)
}

class JanelaDeSelecao:
	def __init__(self, root):
		self.root = root
		self.root.title("Seletor de Simulação")
		self.root.geometry("450x450")

		self.agentes_disponiveis = agentes_disponiveis_map
		self.agente_var = tk.StringVar(self.root)
		self.agente_var.set(list(self.agentes_disponiveis.keys())[0])

		self.tempos_niveis = {"Rápido (200ms)": 200, "Médio (500ms)": 500, "Lento (1000ms)": 1000}
		self.tempo_var = tk.StringVar(self.root); self.tempo_var.set(list(self.tempos_niveis.keys())[0])
		self.modos_reforco = ['imediato', 'atrasado', 'ausente']
		self.reforco_var = tk.StringVar(self.root); self.reforco_var.set(self.modos_reforco[0])

		# --- Widgets Modo Automático ---
		frame_auto = tk.LabelFrame(self.root, text="Modo Automático (Experimento com IA)", padx=10, pady=10)
		frame_auto.pack(fill="x", padx=15, pady=10)

		tk.Label(frame_auto, text="Escolha o Agente:").grid(row=0, column=0, sticky="w", pady=5, padx=5)
		agente_menu = tk.OptionMenu(frame_auto, self.agente_var, *self.agentes_disponiveis.keys())
		agente_menu.grid(row=0, column=1, sticky="ew", pady=5, padx=5)

		tk.Label(frame_auto, text="Nº de Rodadas:").grid(row=1, column=0, sticky="w", pady=5, padx=5)
		self.rodadas_entry = tk.Entry(frame_auto, width=10); self.rodadas_entry.insert(0, "50")
		self.rodadas_entry.grid(row=1, column=1, sticky="w", pady=5, padx=5)

		tk.Label(frame_auto, text="Velocidade (Delay):").grid(row=2, column=0, sticky="w", pady=5, padx=5)
		
		tempo_menu = tk.OptionMenu(frame_auto, self.tempo_var, *self.tempos_niveis.keys())
		tempo_menu.grid(row=2, column=1, sticky="ew", pady=5, padx=5)

		tk.Button(frame_auto, text="Iniciar Experimento Automático", command=self.abrir_experimento_automatico).grid(row=3, column=0, columnspan=2, pady=10)

		# --- Widgets Modo Manual ---
		frame_manual = tk.LabelFrame(self.root, text="Modo Manual (Demonstração Interativa)", padx=10, pady=10)
		frame_manual.pack(fill="x", padx=15, pady=10)

		tk.Label(frame_manual, text="Escolha o Reforço:").grid(row=0, column=0, sticky="w", pady=5, padx=5)
		reforco_menu = tk.OptionMenu(frame_manual, self.reforco_var, *self.modos_reforco)
		reforco_menu.grid(row=0, column=1, sticky="ew", pady=5, padx=5)

		tk.Button(frame_manual, text="Iniciar Simulação Manual", command=self.abrir_simulacao_manual).grid(row=1, column=0, columnspan=2, pady=10)

	def abrir_experimento_automatico(self):
		try:
			rodadas = int(self.rodadas_entry.get());
			if rodadas <= 0: raise ValueError
		except ValueError:
			messagebox.showerror("Erro", "Por favor, insira um número válido de rodadas."); return

		# Pega a tupla (função, descrição)
		agente_nome_descritivo = self.agente_var.get()
		agente_tupla = self.agentes_disponiveis[agente_nome_descritivo]
		agente_func = agente_tupla[0]
		agente_desc = agente_tupla[1]

		tempo_nome_descritivo = self.tempo_var.get()
		delay_ms_selecionado = self.tempos_niveis[tempo_nome_descritivo]

		new_window = tk.Toplevel(self.root)
		GerenciadorDeExperimento(
			new_window, 
			agente_func, 
			agente_desc, 
			rodadas, 
			delay_ms_selecionado
		)

	def abrir_simulacao_manual(self):
		modo_reforco = self.reforco_var.get()
		new_window = tk.Toplevel(self.root)
		SimuladorManual(new_window, modo_reforco)

# ==============================================================================
#  PARTE 6: EXECUÇÃO DO PROGRAMA
# ==============================================================================
if __name__ == "__main__":
	janela_principal = tk.Tk()
	app = JanelaDeSelecao(janela_principal)
	janela_principal.mainloop()
