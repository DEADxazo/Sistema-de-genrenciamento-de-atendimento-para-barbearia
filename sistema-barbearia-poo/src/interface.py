import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from database import BancoDados

class AplicacaoBarbearia(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("BarberPoo | Gestão de Barbearia")
        self.geometry("1000x680")
        self.minsize(820,560)
        self.configure(bg="#101820")
        self.db = BancoDados()
        self.estilizar()
        self.construir()
        self.atualizar()

    def estilizar(self):
        s=ttk.Style(self); s.theme_use("clam")
        s.configure("TFrame",background="#101820")
        s.configure("TLabel",background="#101820",foreground="#f3f4f6",font=("Segoe UI",10))
        s.configure("Titulo.TLabel",font=("Segoe UI",21,"bold"),foreground="#f4b942")
        s.configure("TButton",font=("Segoe UI",10,"bold"),padding=7)
        s.configure("Treeview",rowheight=28)
        s.configure("Treeview.Heading",font=("Segoe UI",9,"bold"))

    def construir(self):
        topo=ttk.Frame(self,padding=18); topo.pack(fill="x")
        ttk.Label(topo,text="BARBER POO",style="Titulo.TLabel").pack(anchor="w")
        ttk.Label(topo,text="Sistema de gerenciamento de atendimento").pack(anchor="w")
        self.abas=ttk.Notebook(self); self.abas.pack(fill="both",expand=True,padx=18,pady=(0,18))
        self.paginas={}
        for chave,titulo in [("clientes","Clientes"),("barbeiros","Barbeiros"),("servicos","Serviços"),("agendamentos","Agendamentos")]:
            p=ttk.Frame(self.abas,padding=14); self.abas.add(p,text=titulo); self.paginas[chave]=p
        self.montar_clientes(); self.montar_barbeiros(); self.montar_servicos(); self.montar_agendamentos()

    def entrada(self,pai,texto,linha,coluna):
        ttk.Label(pai,text=texto).grid(row=linha,column=coluna,sticky="w",padx=5,pady=4)
        e=ttk.Entry(pai,width=25); e.grid(row=linha+1,column=coluna,sticky="ew",padx=5,pady=4); return e

    def tabela(self,pai,cols,titulos):
        f=ttk.Frame(pai); f.pack(fill="both",expand=True,pady=12)
        t=ttk.Treeview(f,columns=cols,show="headings")
        for c,h in zip(cols,titulos): t.heading(c,text=h); t.column(c,width=130,anchor="center")
        sb=ttk.Scrollbar(f,orient="vertical",command=t.yview); t.configure(yscrollcommand=sb.set)
        t.pack(side="left",fill="both",expand=True); sb.pack(side="right",fill="y"); return t

    def montar_clientes(self):
        p=self.paginas["clientes"]; f=ttk.Frame(p); f.pack(fill="x")
        self.cn=self.entrada(f,"Nome",0,0); self.ct=self.entrada(f,"Telefone",0,1)
        self.vip=tk.BooleanVar()
        ttk.Checkbutton(f,text="Cliente VIP",variable=self.vip).grid(row=1,column=2,padx=8)
        ttk.Button(f,text="Cadastrar cliente",command=self.salvar_cliente).grid(row=2,column=0,padx=5)
        self.tc=self.tabela(p,("id","nome","telefone","vip"),("ID","Nome","Telefone","VIP"))

    def montar_barbeiros(self):
        p=self.paginas["barbeiros"]; f=ttk.Frame(p); f.pack(fill="x")
        self.bn=self.entrada(f,"Nome",0,0); self.bt=self.entrada(f,"Telefone",0,1); self.be=self.entrada(f,"Especialidade",0,2)
        ttk.Button(f,text="Cadastrar barbeiro",command=self.salvar_barbeiro).grid(row=2,column=0,padx=5)
        self.tb=self.tabela(p,("id","nome","telefone","especialidade"),("ID","Nome","Telefone","Especialidade"))

    def montar_servicos(self):
        p=self.paginas["servicos"]; f=ttk.Frame(p); f.pack(fill="x")
        self.sd=self.entrada(f,"Descrição",0,0); self.sp=self.entrada(f,"Preço (R$)",0,1); self.st=self.entrada(f,"Duração (min)",0,2)
        ttk.Button(f,text="Cadastrar serviço",command=self.salvar_servico).grid(row=2,column=0,padx=5)
        self.ts=self.tabela(p,("id","descricao","preco","duracao"),("ID","Descrição","Preço","Duração"))

    def montar_agendamentos(self):
        p=self.paginas["agendamentos"]; f=ttk.Frame(p); f.pack(fill="x")
        self.ac=ttk.Combobox(f,state="readonly",width=25); self.ab=ttk.Combobox(f,state="readonly",width=25); self.asv=ttk.Combobox(f,state="readonly",width=25)
        for i,(rot,w) in enumerate([("Cliente",self.ac),("Barbeiro",self.ab),("Serviço",self.asv)]):
            ttk.Label(f,text=rot).grid(row=0,column=i,sticky="w",padx=5); w.grid(row=1,column=i,padx=5,pady=5,sticky="ew")
        self.ad=self.entrada(f,"Data e hora (DD/MM/AAAA HH:MM)",2,0)
        ttk.Button(f,text="Agendar",command=self.salvar_agendamento).grid(row=4,column=0,padx=5,pady=5)
        ttk.Button(f,text="Concluir selecionado",command=lambda:self.mudar_status("Concluído")).grid(row=4,column=1,padx=5)
        ttk.Button(f,text="Cancelar selecionado",command=lambda:self.mudar_status("Cancelado")).grid(row=4,column=2,padx=5)
        self.ta=self.tabela(p,("id","data","cliente","barbeiro","servico","status"),("ID","Data/Hora","Cliente","Barbeiro","Serviço","Status"))

    def limpar(self,*ws):
        for w in ws: w.delete(0,tk.END)

    def salvar_cliente(self):
        n,t=self.cn.get().strip(),self.ct.get().strip()
        if not n or not t: return messagebox.showwarning("Atenção","Informe nome e telefone.")
        self.db.cadastrar_cliente(n,t,self.vip.get()); self.limpar(self.cn,self.ct); self.vip.set(False); self.atualizar()

    def salvar_barbeiro(self):
        n,t,e=self.bn.get().strip(),self.bt.get().strip(),self.be.get().strip()
        if not all((n,t,e)): return messagebox.showwarning("Atenção","Preencha todos os campos.")
        self.db.cadastrar_barbeiro(n,t,e); self.limpar(self.bn,self.bt,self.be); self.atualizar()

    def salvar_servico(self):
        try:
            d=self.sd.get().strip(); preco=float(self.sp.get().replace(",", ".")); dur=int(self.st.get())
            if not d or preco<0 or dur<=0: raise ValueError
            self.db.cadastrar_servico(d,preco,dur); self.limpar(self.sd,self.sp,self.st); self.atualizar()
        except ValueError: messagebox.showerror("Dados inválidos","Informe descrição, preço válido e duração maior que zero.")
        except Exception as e: messagebox.showerror("Erro",str(e))

    def salvar_agendamento(self):
        try:
            clientes=self.db.listar("clientes"); barbeiros=self.db.listar("barbeiros"); servicos=self.db.listar("servicos")
            indices=(self.ac.current(),self.ab.current(),self.asv.current())
            if min(indices)<0: raise ValueError("Selecione cliente, barbeiro e serviço.")
            data=datetime.strptime(self.ad.get().strip(),"%d/%m/%Y %H:%M")
            if data<datetime.now(): raise ValueError("Escolha uma data futura.")
            self.db.criar_agendamento(clientes[indices[0]]["id"],barbeiros[indices[1]]["id"],servicos[indices[2]]["id"],data.strftime("%Y-%m-%d %H:%M"))
            self.limpar(self.ad); self.atualizar(); messagebox.showinfo("Sucesso","Agendamento salvo no banco de dados.")
        except ValueError as e: messagebox.showwarning("Não foi possível agendar",str(e) or "Confira a data.")
        except Exception as e: messagebox.showerror("Erro",str(e))

    def mudar_status(self,status):
        selecionado=self.ta.selection()
        if not selecionado: return messagebox.showwarning("Atenção","Selecione um agendamento.")
        ident=self.ta.item(selecionado[0],"values")[0]
        self.db.atualizar_status(int(ident),status); self.atualizar()

    def preencher(self,tabela,linhas):
        tabela.delete(*tabela.get_children())
        for linha in linhas: tabela.insert("","end",values=linha)

    def atualizar(self):
        clientes=self.db.listar("clientes"); barbeiros=self.db.listar("barbeiros"); servicos=self.db.listar("servicos")
        self.preencher(self.tc,[(r["id"],r["nome"],r["telefone"],"Sim" if r["fidelidade"] else "Não") for r in clientes])
        self.preencher(self.tb,[(r["id"],r["nome"],r["telefone"],r["especialidade"]) for r in barbeiros])
        self.preencher(self.ts,[(r["id"],r["descricao"],f'R$ {r["preco"]:.2f}',r["duracao_min"]) for r in servicos])
        self.ac["values"]=[f'{r["nome"]} (ID {r["id"]})' for r in clientes]
        self.ab["values"]=[f'{r["nome"]} (ID {r["id"]})' for r in barbeiros]
        self.asv["values"]=[f'{r["descricao"]} - R$ {r["preco"]:.2f}' for r in servicos]
        ags=self.db.listar_agendamentos()
        self.preencher(self.ta,[(r["id"],datetime.strptime(r["data_hora"],"%Y-%m-%d %H:%M").strftime("%d/%m/%Y %H:%M"),r["cliente"],r["barbeiro"],r["servico"],r["status"]) for r in ags])

if __name__=="__main__": AplicacaoBarbearia().mainloop()
