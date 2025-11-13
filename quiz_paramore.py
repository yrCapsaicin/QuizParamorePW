from tkinter import *
from tkinter import messagebox
import os

try:
    from PIL import Image, ImageTk
    PIL_OK = True
except:
    PIL_OK = False

# Paleta de cores do Brand New Eyes
# 	#e6dcd4
#  	#fcb82a
#   #c87d29
#   #60391d

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quiz Paramore")
        self.root.geometry("650x520")
        self.root.resizable(False, False)
        self.root.configure(bg="#e6dcd4")

        self.nome = StringVar()
        self.pergunta_atual = 0
        self.acertos = 0
        self.resposta = IntVar()
        self.img_cache = {}

        self.perguntas = [
            {"q": "Qual foi o ano de criação da banda?", "op": ["1999", "2004", "2001", "2002"], "a": 1, "img": "q1.png"},
            {"q": "Qual o nome do álbum que foi lançado pela banda em 2009?", "op": ["Brand New Eyes", "Riot!", "This Is Why", "All We Know Is Falling"], "a": 0, "img": "q2.png"},
            {"q": "Quem são os integrantes atuais da banda?", "op": ["Hayley, Zac e Taylor", "Hayley, Josh e Pericles", "Hayley, Taylor e Jeremy", "Joelma, Zac e Josh"], "a": 0, "img": "q3.png"},
            {"q": "Em que ano ganharam o Grammy de Melhor Álbum de Rock?", "op": ["2018", "2020", "2024", "2015"], "a": 2, "img": "q4.png"},
            {"q": "Qual o nome do cachorro da Hayley?", "op": ["Alf", "Kenobi", "Faustão", "Charlie"], "a": 0, "img": "q5.png"},
            {"q": "Em que mês de 2022 Hayley e Taylor confirmaram relacionamento?", "op": ["Janeiro", "Maio", "Setembro", "Novembro"], "a": 2, "img": "q6.png"},
            {"q": "Qual álbum que fez o Paramore explodir e se tornar muito conhecido?", "op": ["After Laughter", "Riot!", "All We Know Is Falling", "This Is Why"], "a": 1, "img": "q7.png"},
            {"q": "Por que a banda tem o nome 'Paramore'?", "op": ["Termo da igreja de infância da Hayley", "Por conta de uma palavra italiana", "Nome de uma canção famosa que os integrantes da banda gostavam", "Tem origem no sobrenome da mãe de um amigo dos membros da banda. "], "a": 3, "img": "q8.png"},
            {"q": "Qual foi a música que o Paramore escreveu para o filme Crepúsculo?", "op": ["Decode", "Misery Business", "Crushcrushcrush", "Still Into You"], "a": 0, "img": "q9.png"},
            {"q": "O trecho 'With my wide eyes, I've seen worlds that don't belong' pertence a qual música?", "op": ["Miracle", "Hallelujah", "When It Rains", "We Are Broken"], "a": 3, "img": "q10.png"},
            {"q": "Ela é linda né?", "op": ["Não", "Credo", "Sim", "Com certeza, amo ela "], "a": 3, "img": "q11.png"},
            {"q": "Qual curiosidade sobre a vocalista Hayley Williams é falsa?", "op": ["Ela possui 9 tatuagens", "Ela já fez uma música com a banda 'American Football'", "Ela tem uma marca de tintas para cabelo", "Ela odeia o filme cemitério maldito(1993)"], "a": 3, "img": "q12.png"},
            {"q": "Qual foi o integrante que saiu da banda em 2011 e retornou em 2017?", "op": ["Jeremy Davis", "Zac Farro", "Josh Farro", "Taylor York"], "a": 1, "img": "q13.png"},
        ]

        self.tela_inicial()

    def limpar(self):
        for w in self.root.winfo_children():
            w.destroy()

    def estilo_label(self, widget, **kwargs):
        widget.configure(bg=self.root["bg"], **kwargs)
        return widget

    def tela_inicial(self):
        self.limpar()
        self.estilo_label(Label(self.root, text="Quiz Paramore 🦋🎸", font=("Arial", 24, "bold"), fg="#c87d29")).pack(pady=30)
        self.estilo_label(Label(self.root, text="Digite seu nome:", font=("Arial", 12))).pack()
        Entry(self.root, textvariable=self.nome, font=("Arial", 12)).pack(pady=8)
        Button(self.root, text="Iniciar", bg="#fcb82a", fg="black", font=("Arial", 12, "bold"), command=self.iniciar_quiz).pack(pady=15)

    def iniciar_quiz(self):
        if not self.nome.get().strip():
            messagebox.showwarning("Aviso", "Digite seu nome!")
            return
        self.pergunta_atual = 0
        self.acertos = 0
        self.mostrar_pergunta()

    def mostrar_pergunta(self):
        self.limpar()
        q = self.perguntas[self.pergunta_atual]
        self.estilo_label(Label(self.root, text=f"Pergunta {self.pergunta_atual+1}/{len(self.perguntas)} 🎤", font=("Arial", 14, "bold"), fg="#c87d29")).pack(pady=10)
        self.estilo_label(Label(self.root, text=q["q"], wraplength=550, font=("Arial", 13, "bold"))).pack(pady=10)

        # Imagem (se existir e PIL estiver disponível)
        base_dir = os.path.dirname(os.path.abspath(__file__))
        img_path = os.path.join(base_dir, "images", q.get("img", ""))

        if PIL_OK and os.path.exists(img_path):
            try:
                pil_img = Image.open(img_path)
                pil_img.thumbnail((400, 220))
                tk_img = ImageTk.PhotoImage(pil_img)
                self.img_cache[img_path] = tk_img
                Label(self.root, image=tk_img, bg=self.root["bg"]).pack(pady=10)
            except:
                self.estilo_label(Label(self.root, text="(Erro ao carregar imagem)")).pack()
        else:
            self.estilo_label(Label(self.root, text="(Sem imagem)", font=("Arial", 10, "italic"), fg="#555")).pack(pady=5)

        self.resposta.set(-1)
        for i, op in enumerate(q["op"]):
            Radiobutton(self.root, text=op, variable=self.resposta, value=i, bg=self.root["bg"], font=("Arial", 11)).pack(anchor=W, padx=40)

        Button(self.root, text="Confirmar", bg="#fcb82a", fg="white", font=("Arial", 12, "bold"), command=self.confirmar).pack(pady=20)

    def confirmar(self):
        sel = self.resposta.get()
        if sel == -1:
            messagebox.showinfo("Aviso", "Selecione uma resposta!")
            return
        if sel == self.perguntas[self.pergunta_atual]["a"]:
            self.acertos += 1
        self.pergunta_atual += 1
        if self.pergunta_atual < len(self.perguntas):
            self.mostrar_pergunta()
        else:
            self.tela_final()

    def tela_final(self):
        self.limpar()
        self.estilo_label(Label(self.root, text="Resultado do Quiz", font=("Arial", 22, "bold"), fg="#fcb82a")).pack(pady=30)
        self.estilo_label(Label(self.root, text=f"{self.nome.get()}, você acertou {self.acertos} de {len(self.perguntas)}.", font=("Arial", 14))).pack(pady=10)

        if self.acertos == len(self.perguntas):
            msg = "Você é filho da Hayley, certeza 👶"
        elif self.acertos >= len(self.perguntas) * 1.1:
            msg = "Parawhore de verdade!!"
        elif self.acertos >= len(self.perguntas) * 0.9:
            msg = "Fãzão! 💥"
        elif self.acertos >= len(self.perguntas) * 0.7:
            msg = "Fã de carteirinha 🎉"
        elif self.acertos >= len(self.perguntas) * 0.5:
            msg = "Mandou bem!"
        elif self.acertos >= len(self.perguntas) * 0.3:
            msg = "Já ouviu falar da banda"
        else:
            msg = "Sabe de nada..."

        self.estilo_label(Label(self.root, text=f"Classificação: {msg}", font=("Arial", 16, "bold"), fg="#2e2e2e")).pack(pady=15)

        Button(self.root, text="Jogar Novamente", bg="#fcb82a", fg="black", font=("Arial", 12, "bold"), command=self.tela_inicial).pack(side=LEFT, padx=60, pady=20)
        Button(self.root, text="Sair", bg="#60391d", fg="white", font=("Arial", 12, "bold"), command=self.root.destroy).pack(side=RIGHT, padx=60, pady=20)


if __name__ == "__main__":
    root = Tk()
    app = QuizApp(root)
    root.mainloop()
