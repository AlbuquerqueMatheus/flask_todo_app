from flask import (
    Flask,
    request,
    redirect,
    url_for,
    render_template,
    flash,
    session,
)

app = Flask(__name__)
app.secret_key = "teste_secreto"

# Usuário
VALID_USERNAME = "admin"
VALID_PASSWORD = "1234"

tarefas = []


class Tarefa:
    def __init__(self, id_, descricao, concluida=False):
        self.id = id_
        self.descricao = descricao
        self.concluida = concluida


def usuario_logado():
    return session.get("usuario") is not None


def login_obrigatorio():
    if not usuario_logado():
        flash("Você precisa fazer login para acessar esta página.", "error")
        return redirect(url_for("login"))
    return None


def gerar_novo_id():
    if not tarefas:
        return 1
    return max(t.id for t in tarefas) + 1


def listar_tarefas():
    return tarefas


def obter_tarefa_por_id(tarefa_id: int):
    for tarefa in tarefas:
        if tarefa.id == tarefa_id:
            return tarefa
    return None


def criar_tarefa(descricao: str):
    descricao_limpa = descricao.strip()
    if not descricao_limpa:
        return None
    if len(descricao_limpa) > 120:
        descricao_limpa = descricao_limpa[:120]

    novo_id = gerar_novo_id()
    nova_tarefa = Tarefa(id_=novo_id, descricao=descricao_limpa)
    tarefas.append(nova_tarefa)
    return nova_tarefa


def remover_tarefa_por_id(tarefa_id: int):
    global tarefas
    tarefas = [t for t in tarefas if t.id != tarefa_id]


def alternar_conclusao_tarefa(tarefa_id: int):
    tarefa = obter_tarefa_por_id(tarefa_id)
    if tarefa:
        tarefa.concluida = not tarefa.concluida


def atualizar_descricao_tarefa(tarefa_id: int, nova_descricao: str):
    tarefa = obter_tarefa_por_id(tarefa_id)
    if not tarefa:
        return False

    desc = nova_descricao.strip()
    if not desc:
        return False
    if len(desc) > 120:
        desc = desc[:120]

    tarefa.descricao = desc
    return True


# ROTAS DE AUTENTICAÇÃO


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        if username == VALID_USERNAME and password == VALID_PASSWORD:
            session["usuario"] = username
            flash("Login realizado com sucesso!", "success")
            return redirect(url_for("index"))

        flash("Usuário ou senha inválidos.", "error")

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.pop("usuario", None)
    flash("Você saiu do sistema.", "info")
    return redirect(url_for("login"))


# ROTAS DE TAREFAS


@app.route("/", methods=["GET"])
def index():
    redirecionar = login_obrigatorio()
    if redirecionar:
        return redirecionar

    return render_template(
        "index.html",
        tarefas=listar_tarefas(),
        usuario=session.get("usuario"),
    )


@app.route("/adicionar", methods=["POST"])
def adicionar_tarefa():
    redirecionar = login_obrigatorio()
    if redirecionar:
        return redirecionar

    descricao = request.form.get("descricao", "")
    tarefa = criar_tarefa(descricao)

    if tarefa:
        flash("Tarefa adicionada com sucesso!", "success")
    else:
        flash("Descrição inválida. Tente novamente.", "error")

    return redirect(url_for("index"))


@app.route("/remover/<int:tarefa_id>", methods=["POST"])
def remover_tarefa(tarefa_id):
    redirecionar = login_obrigatorio()
    if redirecionar:
        return redirecionar

    remover_tarefa_por_id(tarefa_id)
    flash("Tarefa removida com sucesso.", "info")
    return redirect(url_for("index"))


@app.route("/concluir/<int:tarefa_id>", methods=["POST"])
def concluir_tarefa(tarefa_id):
    redirecionar = login_obrigatorio()
    if redirecionar:
        return redirecionar

    alternar_conclusao_tarefa(tarefa_id)
    flash("Status da tarefa atualizado.", "info")
    return redirect(url_for("index"))


@app.route("/editar/<int:tarefa_id>", methods=["GET", "POST"])
def editar_tarefa(tarefa_id):
    redirecionar = login_obrigatorio()
    if redirecionar:
        return redirecionar

    tarefa = obter_tarefa_por_id(tarefa_id)
    if not tarefa:
        flash("Tarefa não encontrada.", "error")
        return redirect(url_for("index"))

    if request.method == "POST":
        nova_descricao = request.form.get("descricao", "")
        if atualizar_descricao_tarefa(tarefa_id, nova_descricao):
            flash("Tarefa atualizada com sucesso.", "success")
            return redirect(url_for("index"))
        flash("Descrição inválida. Tente novamente.", "error")

    return render_template("editar.html", tarefa=tarefa, usuario=session.get("usuario"))


if __name__ == "__main__":
    app.run()
